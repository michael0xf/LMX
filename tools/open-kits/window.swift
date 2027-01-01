import AppKit
import CoreGraphics

func visibleWindow(_ pid: pid_t) -> CGWindowID? {
    let windows = CGWindowListCopyWindowInfo([.optionOnScreenOnly, .excludeDesktopElements], kCGNullWindowID)
    for info in windows as? [[String: Any]] ?? [] {
        guard info[kCGWindowOwnerPID as String] as? pid_t == pid,
              info[kCGWindowLayer as String] as? Int == 0,
              let bounds = info[kCGWindowBounds as String] as? [String: NSNumber],
              (bounds["Width"]?.intValue ?? 0) >= 320,
              (bounds["Height"]?.intValue ?? 0) >= 200 else { continue }
        return info[kCGWindowNumber as String] as? CGWindowID
    }
    return nil
}

func waitUntil(_ seconds: Int, _ condition: () -> Bool) -> Bool {
    for _ in 0..<(seconds * 5) {
        if condition() { return true }
        RunLoop.current.run(until: Date(timeIntervalSinceNow: 0.2))
    }
    return false
}

func capture(_ id: CGWindowID, _ name: String) throws {
    guard CGPreflightScreenCaptureAccess() else {
        print("No screen recording access, checking window visibility only")
        return
    }
    let shot = Process()
    shot.executableURL = URL(fileURLWithPath: "/usr/sbin/screencapture")
    shot.arguments = ["-x", "-l", String(id), "evidence/\(name).png"]
    try shot.run()
    shot.waitUntilExit()
    precondition(shot.terminationStatus == 0, "Window capture failed")
}

func test() throws {
    let app = Process()
    app.executableURL = URL(fileURLWithPath: "kit/LMX Commander.app/Contents/MacOS/LMX Commander")
    app.environment = ProcessInfo.processInfo.environment.merging(["LMX_KIT_FOREGROUND": "1"]) { _, v in v }
    try app.run()
    defer { if app.isRunning { app.terminate() } }
    let pid = app.processIdentifier
    guard waitUntil(60, { visibleWindow(pid) != nil }),
          let running = NSRunningApplication(processIdentifier: pid)
    else { fatalError("No visible Cocoa window for Commander process \(pid)") }
    Thread.sleep(forTimeInterval: 3)
    guard let id = visibleWindow(pid) else { fatalError("Commander disappeared") }
    print("Commander window \(id), process \(pid)")
    try capture(id, "panels")
    if CGPreflightPostEventAccess() {
        for down in [true, false] {
            CGEvent(keyboardEventSource: nil, virtualKey: 48, keyDown: down)?.postToPid(pid)
        }
        Thread.sleep(forTimeInterval: 1)
        try capture(id, "tab")
    }
    // Native hide/restore checks also work without screen or input permissions.
    running.hide()
    precondition(waitUntil(10, { visibleWindow(pid) == nil }), "Window failed to hide")
    running.unhide()
    running.activate(options: [])
    precondition(waitUntil(10, { visibleWindow(pid) != nil }), "Window failed to reopen")
    precondition(app.isRunning)
    try "Commander visible, hidden and restored in process \(pid)\n".write(
        toFile: "evidence/window.txt", atomically: true, encoding: .utf8)
}

try test()
