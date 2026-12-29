import Foundation

print("Hello from FindXYZ, built on a GitHub macOS runner.")
print("Architecture: \(ProcessInfo.processInfo.machineHardwareName ?? "unknown")")

extension ProcessInfo {
    var machineHardwareName: String? {
        var size = 0
        sysctlbyname("machdep.cpu.brand_string", nil, &size, nil, 0)
        guard size > 0 else { return nil }
        var value = [CChar](repeating: 0, count: size)
        sysctlbyname("machdep.cpu.brand_string", &value, &size, nil, 0)
        return String(cString: value)
    }
}
