#include "platform.h"

#include <algorithm>
#include <atomic>
#include <chrono>
#include <condition_variable>
#include <cstdio>
#include <cstdlib>
#include <cstdint>
#include <cstring>
#include <ctime>
#include <filesystem>
#include <map>
#include <memory>
#include <mutex>
#include <random>
#include <regex>
#include <string>
#include <thread>
#include <vector>

#ifdef _WIN32
#define WIN32_LEAN_AND_MEAN
#include <windows.h>
#else
#include <cerrno>
#include <csignal>
#include <fcntl.h>
#include <sys/stat.h>
#include <sys/wait.h>
#include <unistd.h>
extern char **environ;
#endif

namespace {
namespace fs = std::filesystem;
using Clock = std::chrono::steady_clock;

fs::path path_of(const char *utf8) { return fs::u8path(utf8); }

char *copy_string(const std::string &text)
{
    auto *copy = static_cast<char *>(std::malloc(text.size() + 1));
    if (copy) std::memcpy(copy, text.c_str(), text.size() + 1);
    return copy;
}

#ifdef _WIN32
std::wstring wide(const char *text) { return path_of(text).wstring(); }

std::string utf8(const wchar_t *text)
{
    return fs::path(text).u8string();
}

class Handle {
    HANDLE handle_;
public:
    explicit Handle(HANDLE handle = nullptr) : handle_(handle) {}
    ~Handle() { if (valid()) CloseHandle(handle_); }
    Handle(const Handle &) = delete;
    Handle &operator=(const Handle &) = delete;
    HANDLE get() const { return handle_; }
    bool valid() const { return handle_ && handle_ != INVALID_HANDLE_VALUE; }
};
#endif

struct Request {
    std::atomic<bool> cancelled{false};
    std::string id;
    std::string record;
    std::string repo;
    std::string config;
};

std::mutex requests_mutex;
std::condition_variable requests_empty;
std::map<std::string, std::shared_ptr<Request>> requests;
std::mutex output_mutex;
std::mutex error_mutex;

int stop_reason(void *ticket, double started, double timeout, int floor_mb)
{
    if (devp_cancelled(ticket)) return 1;
    if (devp_clock() - started >= timeout) return 2;
    const int memory = floor_mb ? devp_memory_mb() : -1;
    if (memory >= 0 && memory < floor_mb) return 3;
    return 0;
}

std::string suffix()
{
    std::random_device random;
    char text[24];
    std::snprintf(text, sizeof(text), "%08x%04x", random(), random() & 0xffff);
    return text;
}
}

extern "C" void dev_serve_worker(char *record, size_t count, char *repo, char *config, void *ticket);
extern "C" int dev_main(int argc, char **argv);

#ifdef _WIN32
int wmain(int argc, wchar_t **wide_args)
{
    // The permit reason and config paths use UTF-8 inside L2.
    std::vector<std::string> arguments;
    arguments.reserve(argc);
    for (int i = 0; i < argc; ++i) arguments.push_back(utf8(wide_args[i]));
    std::vector<char *> argv;
    argv.reserve(static_cast<size_t>(argc) + 1);
    for (auto &argument : arguments) argv.push_back(argument.data());
    argv.push_back(nullptr);
    return dev_main(argc, argv.data());
}
#else
int main(int argc, char **argv) { return dev_main(argc, argv); }
#endif

int devp_mkdir(const char *path)
{
    std::error_code error;
    if (fs::create_directory(path_of(path), error)) return 0;
    if (!error || error == std::errc::file_exists) return 1;
    return -1;
}

int devp_makedirs(const char *path)
{
    std::error_code error;
    fs::create_directories(path_of(path), error);
    return error ? 1 : 0;
}

int devp_rmdir(const char *path)
{
    std::error_code error;
    auto dir = path_of(path);
    if (fs::symlink_status(dir, error).type() != fs::file_type::directory) return 1;
    return fs::remove(dir, error) && !error ? 0 : 1;
}

int devp_unlink(const char *path)
{
    std::error_code error;
    auto file = path_of(path);
    if (fs::is_directory(fs::symlink_status(file, error))) return 1;
    error.clear();
    fs::remove(file, error);
    return error ? 1 : 0;
}

int devp_is_link(const char *path)
{
#ifdef _WIN32
    const auto flags = GetFileAttributesW(wide(path).c_str());
    return flags != INVALID_FILE_ATTRIBUTES && (flags & FILE_ATTRIBUTE_REPARSE_POINT) != 0;
#else
    std::error_code error;
    return fs::is_symlink(fs::symlink_status(path_of(path), error));
#endif
}

int devp_is_absolute(const char *path) { return path_of(path).is_absolute(); }

char *devp_path_key(const char *path)
{
    try {
#ifdef _WIN32
        auto input = wide(path);
        DWORD size = GetFullPathNameW(input.c_str(), 0, nullptr, nullptr);
        if (!size) return nullptr;
        std::wstring full(size, L'\0');
        DWORD count = GetFullPathNameW(input.c_str(), size, full.data(), nullptr);
        if (!count || count >= size) return nullptr;
        full.resize(count);
        size = LCMapStringEx(LOCALE_NAME_INVARIANT, LCMAP_LOWERCASE, full.c_str(), -1,
                             nullptr, 0, nullptr, nullptr, 0);
        if (!size) return nullptr;
        std::wstring lower(size, L'\0');
        if (!LCMapStringEx(LOCALE_NAME_INVARIANT, LCMAP_LOWERCASE, full.c_str(), -1,
                           lower.data(), size, nullptr, nullptr, 0)) return nullptr;
        return copy_string(utf8(lower.c_str()));
#else
        return copy_string(fs::absolute(path_of(path)).lexically_normal().u8string());
#endif
    } catch (...) { return nullptr; }
}

int devp_copy_file(const char *source, const char *destination)
{
    std::error_code error;
    fs::copy_file(path_of(source), path_of(destination), fs::copy_options::overwrite_existing, error);
    return error ? 1 : 0;
}

int devp_copy_tree(const char *source, const char *destination)
{
    std::error_code error;
    fs::copy(path_of(source), path_of(destination), fs::copy_options::recursive, error);
    return error ? 1 : 0;
}

int devp_file_state(const char *path, size_t *bytes, size_t *mtime_ns)
{
#ifdef _WIN32
    Handle file(CreateFileW(wide(path).c_str(), FILE_READ_ATTRIBUTES,
                            FILE_SHARE_READ | FILE_SHARE_WRITE | FILE_SHARE_DELETE,
                            nullptr, OPEN_EXISTING, FILE_FLAG_BACKUP_SEMANTICS, nullptr));
    BY_HANDLE_FILE_INFORMATION info{};
    if (!file.valid() || !GetFileInformationByHandle(file.get(), &info) ||
        (info.dwFileAttributes & FILE_ATTRIBUTE_DIRECTORY)) return 1;
    ULARGE_INTEGER time;
    time.LowPart = info.ftLastWriteTime.dwLowDateTime;
    time.HighPart = info.ftLastWriteTime.dwHighDateTime;
    *bytes = static_cast<size_t>((uint64_t(info.nFileSizeHigh) << 32) | info.nFileSizeLow);
    *mtime_ns = static_cast<size_t>((time.QuadPart - 116444736000000000ULL) * 100ULL);
#else
    struct stat info{};
    if (stat(path, &info) || !S_ISREG(info.st_mode)) return 1;
#ifdef __APPLE__
    const auto time = info.st_mtimespec;
#else
    const auto time = info.st_mtim;
#endif
    *bytes = static_cast<size_t>(info.st_size);
    *mtime_ns = static_cast<size_t>(time.tv_sec) * 1000000000ULL + time.tv_nsec;
#endif
    return 0;
}

int devp_write_atomic(const char *path, const char *text, size_t count)
{
    try {
        auto temporary = std::string(path) + "." + suffix() + ".tmp";
        bool good = false;
#ifdef _WIN32
        {
            Handle out(CreateFileW(wide(temporary.c_str()).c_str(), GENERIC_WRITE, 0, nullptr,
                                   CREATE_NEW, FILE_ATTRIBUTE_NORMAL, nullptr));
            if (!out.valid()) return 1;
            DWORD sent = 0;
            good = count <= MAXDWORD &&
                   WriteFile(out.get(), text, static_cast<DWORD>(count), &sent, nullptr) &&
                   sent == count && WriteFile(out.get(), "\n", 1, &sent, nullptr) && sent == 1;
        }
#else
        FILE *out = std::fopen(temporary.c_str(), "wbx");
        if (!out) return 1;
        good = std::fwrite(text, 1, count, out) == count && std::fputc('\n', out) != EOF;
        if (std::fclose(out)) good = false;
#endif
        if (good) {
#ifdef _WIN32
            for (int attempt = 0; attempt < 20; ++attempt) {
                if (MoveFileExW(wide(temporary.c_str()).c_str(), wide(path).c_str(), MOVEFILE_REPLACE_EXISTING))
                    return 0;
                if (GetLastError() != ERROR_ACCESS_DENIED && GetLastError() != ERROR_SHARING_VIOLATION) break;
                std::this_thread::sleep_for(std::chrono::milliseconds(50));
            }
#else
            if (!std::rename(temporary.c_str(), path)) return 0;
#endif
        }
        devp_unlink(temporary.c_str());
    } catch (...) {}
    return 1;
}

double devp_epoch()
{
    return std::chrono::duration<double>(std::chrono::system_clock::now().time_since_epoch()).count();
}

double devp_clock() { return std::chrono::duration<double>(Clock::now().time_since_epoch()).count(); }

int devp_pid()
{
#ifdef _WIN32
    return static_cast<int>(GetCurrentProcessId());
#else
    return static_cast<int>(getpid());
#endif
}

char *devp_run_suffix()
{
    try {
        char date[32];
        const auto current = std::time(nullptr);
        static std::mutex clock_mutex;
        std::lock_guard<std::mutex> guard(clock_mutex);
        if (!std::strftime(date, sizeof(date), "%Y%m%d-%H%M%S-", std::localtime(&current))) return nullptr;
        return copy_string(std::string(date) + suffix());
    } catch (...) { return nullptr; }
}

char **devp_environment()
{
    try {
        std::vector<std::string> entries;
#ifdef _WIN32
        auto *block = GetEnvironmentStringsW();
        if (!block) return nullptr;
        for (auto *entry = block; *entry; entry += std::wcslen(entry) + 1) {
            if (*entry != L'=') entries.push_back(utf8(entry));
        }
        FreeEnvironmentStringsW(block);
#else
        for (auto **entry = environ; *entry; ++entry) entries.emplace_back(*entry);
#endif
        auto **rows = static_cast<char **>(std::calloc(entries.size() + 1, sizeof(char *)));
        if (!rows) return nullptr;
        for (size_t i = 0; i < entries.size(); ++i) {
            rows[i] = copy_string(entries[i]);
            if (!rows[i]) {
                devp_free_environment(rows);
                return nullptr;
            }
        }
        return rows;
    } catch (...) { return nullptr; }
}

void devp_free_environment(char **environment)
{
    if (!environment) return;
    for (size_t i = 0; environment[i]; ++i) std::free(environment[i]);
    std::free(environment);
}

int devp_regex(const char *pattern, const char *line)
{
    try { return std::regex_search(line, std::regex(pattern)); }
    catch (const std::regex_error &) { return -1; }
}

void devp_sort_strings(char **strings, size_t count)
{
    std::sort(strings, strings + count, [](auto a, auto b) { return std::strcmp(a, b) < 0; });
}

int devp_memory_mb()
{
#ifdef _WIN32
    MEMORYSTATUSEX info{};
    info.dwLength = sizeof(info);
    if (!GlobalMemoryStatusEx(&info)) return -2;
    return static_cast<int>(std::min(info.ullAvailPhys, info.ullAvailPageFile) / (1024 * 1024));
#else
    return -1;
#endif
}

int devp_run(char **argv, const char *command, char **environment, const char *cwd,
             const char *log, double timeout, int floor_mb, void *ticket, char *exit_text)
{
    const double started = devp_clock();
    exit_text[0] = '\0';
    if (devp_cancelled(ticket)) return 1;
#ifdef _WIN32
    try {
        auto exe = wide(argv[0]);
        auto cmd = wide(command);
        auto work = wide(cwd);
        auto output_path = wide(log);
        std::vector<std::wstring> entries;
        for (auto **p = environment; *p; ++p) entries.push_back(wide(*p));
        std::sort(entries.begin(), entries.end(), [](const auto &a, const auto &b) {
            return _wcsicmp(a.c_str(), b.c_str()) < 0;
        });
        std::vector<wchar_t> env;
        for (const auto &row : entries) env.insert(env.end(), row.c_str(), row.c_str() + row.size() + 1);
        if (env.empty()) env.push_back(L'\0');
        env.push_back(L'\0');

        SECURITY_ATTRIBUTES inherit{sizeof(inherit), nullptr, TRUE};
        Handle input(CreateFileW(L"NUL", GENERIC_READ, FILE_SHARE_READ | FILE_SHARE_WRITE,
                                &inherit, OPEN_EXISTING, 0, nullptr));
        Handle output(CreateFileW(output_path.c_str(), GENERIC_WRITE, FILE_SHARE_READ,
                                 &inherit, CREATE_ALWAYS, FILE_ATTRIBUTE_NORMAL, nullptr));
        Handle job(CreateJobObjectW(nullptr, nullptr));
        if (!input.valid() || !output.valid() || !job.valid()) return 4;
        JOBOBJECT_EXTENDED_LIMIT_INFORMATION limits{};
        limits.BasicLimitInformation.LimitFlags = JOB_OBJECT_LIMIT_KILL_ON_JOB_CLOSE;
        if (!SetInformationJobObject(job.get(), JobObjectExtendedLimitInformation, &limits, sizeof(limits))) return 4;

        SIZE_T bytes = 0;
        InitializeProcThreadAttributeList(nullptr, 1, 0, &bytes);
        std::vector<unsigned char> storage(bytes);
        STARTUPINFOEXW startup{};
        startup.StartupInfo.cb = sizeof(startup);
        startup.StartupInfo.dwFlags = STARTF_USESTDHANDLES;
        startup.StartupInfo.hStdInput = input.get();
        startup.StartupInfo.hStdOutput = startup.StartupInfo.hStdError = output.get();
        startup.lpAttributeList = reinterpret_cast<LPPROC_THREAD_ATTRIBUTE_LIST>(storage.data());
        if (!InitializeProcThreadAttributeList(startup.lpAttributeList, 1, 0, &bytes)) return 4;
        HANDLE allowed[] = {input.get(), output.get()};
        const bool listed = UpdateProcThreadAttribute(startup.lpAttributeList, 0, PROC_THREAD_ATTRIBUTE_HANDLE_LIST,
                                                       allowed, sizeof(allowed), nullptr, nullptr);
        PROCESS_INFORMATION spawned{};
        const auto flags = CREATE_SUSPENDED | CREATE_NO_WINDOW | CREATE_UNICODE_ENVIRONMENT | EXTENDED_STARTUPINFO_PRESENT;
        const bool launched = listed && CreateProcessW(exe.c_str(), cmd.data(), nullptr, nullptr, TRUE, flags,
                                                       env.data(), work.c_str(), &startup.StartupInfo, &spawned);
        DeleteProcThreadAttributeList(startup.lpAttributeList);
        if (!launched) return 4;
        Handle process(spawned.hProcess);
        Handle thread(spawned.hThread);
        if (!AssignProcessToJobObject(job.get(), process.get()) || ResumeThread(thread.get()) == DWORD(-1)) {
            TerminateProcess(process.get(), 1);
            WaitForSingleObject(process.get(), 10000);
            return 4;
        }
        DWORD code = 0;
        int state = 0;
        for (;;) {
            const DWORD wait = WaitForSingleObject(process.get(), 0);
            if (wait == WAIT_OBJECT_0) {
                if (!GetExitCodeProcess(process.get(), &code)) state = 4;
                break;
            }
            if (wait != WAIT_TIMEOUT) { state = 4; break; }
            state = stop_reason(ticket, started, timeout, floor_mb);
            if (state) break;
            std::this_thread::sleep_for(std::chrono::milliseconds(100));
        }
        TerminateJobObject(job.get(), 1);
        WaitForSingleObject(process.get(), 10000);
        auto deadline = Clock::now() + std::chrono::seconds(10);
        JOBOBJECT_BASIC_ACCOUNTING_INFORMATION active{};
        for (;;) {
            if (!QueryInformationJobObject(job.get(), JobObjectBasicAccountingInformation, &active,
                                           sizeof(active), nullptr)) return 4;
            if (active.ActiveProcesses == 0) break;
            if (Clock::now() >= deadline) return 4;
            std::this_thread::sleep_for(std::chrono::milliseconds(10));
        }
        if (!state) std::snprintf(exit_text, 32, "%d", static_cast<int32_t>(code));
        return state;
    } catch (...) { return 4; }
#else
    (void)command;
    int output = open(log, O_WRONLY | O_CREAT | O_TRUNC | O_CLOEXEC, 0666);
    int input = open("/dev/null", O_RDONLY | O_CLOEXEC);
    if (input < 0 || output < 0) {
        if (input >= 0) close(input);
        if (output >= 0) close(output);
        return 4;
    }
    int failed[2];
    if (pipe(failed)) { close(input); close(output); return 4; }
    fcntl(failed[0], F_SETFD, FD_CLOEXEC);
    fcntl(failed[1], F_SETFD, FD_CLOEXEC);
    const pid_t pid = fork();
    if (!pid) {
        close(failed[0]);
        if (setsid() >= 0 && chdir(cwd) == 0 && dup2(input, STDIN_FILENO) >= 0 &&
            dup2(output, STDOUT_FILENO) >= 0 && dup2(output, STDERR_FILENO) >= 0)
            execve(argv[0], argv, environment);
        const int error = errno;
        (void)write(failed[1], &error, sizeof(error));
        _exit(127);
    }
    close(failed[1]);
    close(input);
    close(output);
    if (pid < 0) { close(failed[0]); return 4; }
    int error = 0;
    ssize_t handshake;
    do { handshake = read(failed[0], &error, sizeof(error)); } while (handshake < 0 && errno == EINTR);
    close(failed[0]);
    if (handshake != 0) {
        kill(-pid, SIGKILL);
        kill(pid, SIGKILL);
        while (waitpid(pid, nullptr, 0) < 0 && errno == EINTR) {}
        return 4;
    }
    int code = 0, state = 0;
    bool reaped = false;
    for (;;) {
        const pid_t waited = waitpid(pid, &code, WNOHANG);
        if (waited == pid) { reaped = true; break; }
        if (waited < 0 && errno != EINTR) { state = 4; break; }
        state = stop_reason(ticket, started, timeout, floor_mb);
        if (state) break;
        std::this_thread::sleep_for(std::chrono::milliseconds(100));
    }
    kill(-pid, SIGKILL);
    if (!reaped) {
        kill(pid, SIGKILL);
        while (waitpid(pid, nullptr, 0) < 0 && errno == EINTR) {}
    }
    if (!state) std::snprintf(exit_text, 32, "%d", WIFEXITED(code) ? WEXITSTATUS(code) : -WTERMSIG(code));
    return state;
#endif
}

int devp_start(const char *id, const char *record, size_t count, const char *repo, const char *config)
{
    try {
        auto req = std::make_shared<Request>();
        req->id = id;
        req->record.assign(record, count);
        req->repo = repo;
        req->config = config;
        std::lock_guard<std::mutex> guard(requests_mutex);
        if (!requests.emplace(req->id, req).second) return 1;
        try {
            std::thread([req] {
                dev_serve_worker(req->record.data(), req->record.size(), req->repo.data(), req->config.data(), req.get());
                std::lock_guard<std::mutex> guard(requests_mutex);
                requests.erase(req->id);
                requests_empty.notify_all();
            }).detach();
        } catch (...) {
            requests.erase(req->id);
            return 1;
        }
        return 0;
    } catch (...) { return 1; }
}

void devp_cancel(const char *id)
{
    std::lock_guard<std::mutex> guard(requests_mutex);
    auto request = requests.find(id);
    if (request != requests.end()) request->second->cancelled.store(true);
}

int devp_cancelled(void *ticket) { return ticket && static_cast<Request *>(ticket)->cancelled.load(); }

void devp_drain()
{
    std::unique_lock<std::mutex> guard(requests_mutex);
    for (const auto &item : requests) item.second->cancelled.store(true);
    requests_empty.wait(guard, [] { return requests.empty(); });
}

void devp_output_lock() { output_mutex.lock(); }
void devp_output_unlock() { output_mutex.unlock(); }

void devp_log_error(const char *path, const char *line, size_t count)
{
    std::lock_guard<std::mutex> guard(error_mutex);
    std::fputs("lmx-dev L2: ", stderr);
    std::fwrite(line, 1, count, stderr);
    std::fputc('\n', stderr);
    std::fflush(stderr);
    if (!path || !*path) return;
    try {
        auto row = std::string(line, count) + '\n';
#ifdef _WIN32
        Handle log(CreateFileW(wide(path).c_str(), FILE_APPEND_DATA,
                               FILE_SHARE_READ | FILE_SHARE_WRITE | FILE_SHARE_DELETE,
                               nullptr, OPEN_ALWAYS, FILE_ATTRIBUTE_NORMAL, nullptr));
        DWORD sent = 0;
        if (log.valid() && row.size() <= MAXDWORD)
            WriteFile(log.get(), row.data(), static_cast<DWORD>(row.size()), &sent, nullptr);
#else
        const int log = open(path, O_WRONLY | O_CREAT | O_APPEND | O_CLOEXEC, 0666);
        if (log >= 0) {
            (void)write(log, row.data(), row.size());
            close(log);
        }
#endif
    } catch (...) {}
}
