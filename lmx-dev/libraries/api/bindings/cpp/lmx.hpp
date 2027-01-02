#ifndef LMX_CPP_HPP
#define LMX_CPP_HPP
#include <lmx.h>
#include <lmx_loader.h>
#include <memory>
#include <stdexcept>
#include <string>
#include <utility>
#include <vector>

namespace lmx {
struct error : std::runtime_error {
    int code;
    error(int n, const char *s) : std::runtime_error(s ? s : "LMX failure"), code(n) {}
};

namespace detail {
inline const char *name(const std::string& s) {
    if (s.find('\0') != std::string::npos) throw std::invalid_argument("NUL in LMX name");
    return s.c_str();
}
struct session {
    lmx_ctx *p;
    session() : p(lmx_open(LMX_ABI_1)) {
        if (!p) throw error(LMX_CONTEXT, "lmx_open failed");
    }
    session(const session&) = delete;
    session& operator=(const session&) = delete;
    ~session() { if (p) lmx_close(p); }
    lmx_ctx *get() const {
        if (!p) throw std::logic_error("closed LMX context");
        return p;
    }
    void check(int rc) const {
        if (rc) throw error(rc, lmx_error(get()));
    }
};
}

class context;
class value {
    friend class context;
    std::shared_ptr<detail::session> session_;
    lmx_val *p_;
    value(const std::shared_ptr<detail::session>& s, lmx_val *p) : session_(s), p_(p) {
        if (!p) {
            s->check(lmx_status(s->get()));
            throw error(LMX_CONTEXT, "missing LMX value");
        }
    }
    lmx_val *ptr() const {
        if (!p_) throw std::logic_error("closed LMX value");
        return p_;
    }
    lmx_val *borrow(const value *v) const {
        if (!v) return nullptr;
        if (session_ != v->session_) throw error(LMX_CONTEXT, "different LMX contexts");
        return v->ptr();
    }
public:
    value(value&& other) noexcept : session_(std::move(other.session_)), p_(other.p_) {
        other.p_ = nullptr;
    }
    value& operator=(value&& other) noexcept {
        std::swap(p_, other.p_);
        session_.swap(other.session_);
        return *this;
    }
    ~value() { close(); }
    void close() noexcept {
        if (p_) lmx_release(p_);
        p_ = nullptr;
        session_.reset();
    }
    int kind() const { int k; int rc = lmx_kind(ptr(), &k); session_->check(rc); return k; }
    size_t count() const { size_t n; int rc = lmx_count(ptr(), &n); session_->check(rc); return n; }
    value at(size_t i) const { return value(session_, lmx_at(ptr(), i)); }
    value key(size_t i) const { return value(session_, lmx_key(ptr(), i)); }
    value get(const std::string& k) const { return value(session_, lmx_get(ptr(), detail::name(k))); }
    value nth(const std::string& k, size_t i) const {
        return value(session_, lmx_nth(ptr(), k.data(), k.size(), i));
    }
    long as_long() const { long x; int rc = lmx_as_long(ptr(), &x); session_->check(rc); return x; }
    double as_double() const { double x; int rc = lmx_as_double(ptr(), &x); session_->check(rc); return x; }
    std::string view() const {
        const void *bytes; size_t n;
        int rc = lmx_view(ptr(), &bytes, &n);
        session_->check(rc);
        return n ? std::string(static_cast<const char *>(bytes), n) : std::string();
    }
    value write() const { return value(session_, lmx_write(ptr())); }
    std::string dumps() const { return write().view(); }
    void put(const std::string& k, long x) {
        int rc = lmx_put_long(ptr(), detail::name(k), x);
        session_->check(rc);
    }
    void put(const std::string& k, const value& v) {
        int rc = lmx_put(ptr(), detail::name(k), borrow(&v));
        session_->check(rc);
    }
    void append(const value& v) {
        int rc = lmx_append(ptr(), nullptr, borrow(&v));
        session_->check(rc);
    }
    void append(const std::string& k, const value& v) {
        int rc = lmx_append(ptr(), detail::name(k), borrow(&v));
        session_->check(rc);
    }
    void erase(size_t i) { int rc = lmx_erase(ptr(), i); session_->check(rc); }
    value bind(const std::string& k) const { return value(session_, lmx_bind(ptr(), detail::name(k))); }
    value invoke(const std::vector<const value *>& args = {}, const value *named = nullptr) const {
        std::vector<lmx_val *> raw;
        for (const auto *v : args) {
            if (!v) throw std::invalid_argument("missing LMX argument");
            raw.push_back(borrow(v));
        }
        return value(session_, lmx_invoke(ptr(), raw.size(), raw.empty() ? nullptr : raw.data(), borrow(named)));
    }
};

class context {
    std::shared_ptr<detail::session> session_;
    lmx_ctx *ptr() const { return session_->get(); }
    lmx_val *borrow(const value *v) const {
        if (!v) return nullptr;
        if (v->session_ != session_) throw error(LMX_CONTEXT, "different LMX contexts");
        return v->ptr();
    }
public:
    context() : session_(std::make_shared<detail::session>()) {}
    context(const context&) = delete;
    context& operator=(const context&) = delete;
    static unsigned long abi() { return lmx_abi(); }
    void close() {
        if (session_->p) {
            session_->check(lmx_close(ptr()));
            session_->p = nullptr;
        }
    }
    int status() const { return lmx_status(ptr()); }
    std::string last_error() const { const char *e = lmx_error(ptr()); return e ? e : ""; }
    value diagnostic() const { return value(session_, lmx_diagnostic(ptr())); }
    value read(const std::string& s) const { return value(session_, lmx_read(ptr(), s.data(), s.size())); }
    value message(const std::string& s) const { return value(session_, lmx_message(ptr(), s.data(), s.size())); }
    std::string message_text(const std::string& s) const { return message(s).dumps(); }
    value make(int kind = LMX_STRUCT) const { return value(session_, lmx_new(ptr(), kind)); }
    value integer(long x) const { return value(session_, lmx_long(ptr(), x)); }
    value real(double x) const { return value(session_, lmx_double(ptr(), x)); }
    value boolean(bool x) const { return value(session_, lmx_bool(ptr(), x)); }
    value text(const std::string& s) const { return value(session_, lmx_text(ptr(), s.data(), s.size())); }
    value bytes(const std::string& s) const { return value(session_, lmx_bytes(ptr(), s.data(), s.size())); }
    value run(const std::string& op, const value *in = nullptr, const value *options = nullptr) const {
        return value(session_, lmx_do(ptr(), detail::name(op), borrow(in), borrow(options)));
    }
};
inline int loader_check() { return lmx_loader_check(); }
inline std::string loader_list(const char *folder = nullptr, bool online = false, bool consent = false) {
    size_t size = 0;
    int status = lmx_loader_list(folder, online, consent, nullptr, 0, &size);
    if (status || !size) throw error(LMX_IO, "Cannot read module catalogue");
    std::vector<char> bytes(size);
    status = lmx_loader_list(folder, 0, 0, bytes.data(), bytes.size(), &size);
    if (status || !size) throw error(LMX_IO, "Cannot retrieve module catalogue");
    return std::string(bytes.data(), size - 1);
}
inline int loader_install(const std::string& selection, size_t& completed, const char *folder = nullptr,
                          bool online = false, bool consent = false) {
    return lmx_loader_install(detail::name(selection), folder, online, consent, &completed);
}
inline int loader_apply(const std::string& action, const char *name = nullptr,
                        const char *version = nullptr, const char *folder = nullptr,
                        bool online = false, bool consent = false) {
    return lmx_loader_apply(detail::name(action), name, version, folder, online, consent);
}
}
#endif
