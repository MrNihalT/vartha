import SwiftUI
import CryptoKit

enum PreviewSetup {
    struct Manifest: Decodable {
        struct File: Decodable { let path: String; let size: Int64 }
        let wheels: [File]
        let models: [File]
        var files: [File] { wheels + models }
    }

    static let root = FileManager.default.urls(for: .applicationSupportDirectory, in: .userDomainMask)[0]
        .appendingPathComponent("Vartha/preview-1", isDirectory: true)
    static let python = root.appendingPathComponent("python/bin/python3.12")
    static let tools = Bundle.main.resourceURL!.appendingPathComponent("tools/mac")
    static let environment = ["PATH": "/usr/bin:/bin", "HOME": NSHomeDirectory(), "VARTHA_DATA": root.path]
    static let manifestData = try? Data(contentsOf: tools.appendingPathComponent("downloads.json"))
    static let manifest = manifestData.flatMap { try? JSONDecoder().decode(Manifest.self, from: $0) }

    static func size(_ path: String) -> Int64 {
        let url = root.appendingPathComponent(path)
        return Int64((try? url.resourceValues(forKeys: [.fileSizeKey]).fileSize) ?? 0)
    }

    static var ready: Bool {
        guard let manifest, let manifestData,
              let marker = try? String(contentsOf: root.appendingPathComponent(".ready"), encoding: .utf8),
              marker == SHA256.hash(data: manifestData).map({ String(format: "%02x", $0) }).joined(),
              FileManager.default.isExecutableFile(atPath: python.path),
              size("models/weights/speakers/model.onnx") > 0 else { return false }
        return manifest.models.allSatisfy { size($0.path) == $0.size }
    }

    static var fraction: Double {
        guard let files = manifest?.files else { return 0 }
        let total = files.reduce(Int64(0)) { $0 + $1.size }
        let saved = files.reduce(Int64(0)) { bytes, item in
            bytes + min(item.size, max(size(item.path), size(item.path + ".part")))
        }
        return Double(saved) / Double(max(total, 1))
    }
}

@MainActor final class PreviewInstaller: ObservableObject {
    @Published private(set) var ready = PreviewSetup.ready
    @Published private(set) var running: Process?
    @Published private(set) var status = ""
    @Published private(set) var failed = false
    @Published private(set) var stopped = false
    func start() async {
        guard running == nil else { return }
        failed = false
        stopped = false
        status = "Starting setup…"
        let task = Process(), pipe = Pipe()
        task.executableURL = URL(fileURLWithPath: "/bin/bash")
        task.environment = PreviewSetup.environment
        task.arguments = [PreviewSetup.tools.appendingPathComponent("setup.sh").path, PreviewSetup.root.path]
        task.standardOutput = pipe
        task.standardError = FileHandle.nullDevice
        task.standardInput = FileHandle.nullDevice
        running = task
        defer { running = nil }
        do {
            try task.run()
            for try await line in pipe.fileHandleForReading.bytes.lines { status = line }
            // Process termination can follow the last line by a few milliseconds.
            while task.isRunning { try await Task.sleep(for: .milliseconds(100)) }
            ready = task.terminationStatus == 0 && PreviewSetup.ready
        } catch {
            if task.isRunning { stop() }
        }
        failed = !ready && !stopped
    }

    func stop() {
        guard let running, running.isRunning else { return }
        stopped = true
        let pid = running.processIdentifier
        if pid > 1 && getpgid(pid) == pid {
            kill(-pid, SIGTERM)
        } else {
            running.terminate()
        }
    }

}

struct PreviewRoot: View {
    @ObservedObject var studio: Studio
    @StateObject private var setup = PreviewInstaller()
    @AppStorage("malayalamInterface") private var malayalam = false

    func label(_ english: String, _ ml: String) -> String { malayalam ? ml : english }

    var body: some View {
        if setup.ready {
            Workspace(studio: studio)
        } else {
            VStack(alignment: .leading, spacing: 22) {
                HStack {
                    Label("Vartha Preview", systemImage: "waveform").font(.headline).foregroundStyle(.teal)
                    Spacer()
                    Button(malayalam ? "English" : "മലയാളം") { malayalam.toggle() }
                }
                Text(label("Set up offline transcription", "ഓഫ്‌ലൈൻ ഉപയോഗത്തിന് തയ്യാറാക്കുക"))
                    .font(.largeTitle.bold())
                Text(label("Download 3.6 GB once for Malayalam, English and speaker labels. Allow 8 GB of free space. Keep Vartha open until setup finishes.",
                           "മലയാളം, ഇംഗ്ലീഷ്, സംസാരിക്കുന്നവരെ വേർതിരിക്കൽ എന്നിവയ്ക്ക് ഒരിക്കൽ 3.6 GB ഡൗൺലോഡ് ചെയ്യണം. 8 GB സ്ഥലവും ഇന്റർനെറ്റും വേണം. പൂർത്തിയാകും വരെ ആപ്പ് തുറന്നുവയ്ക്കുക."))
                    .font(.title3).fixedSize(horizontal: false, vertical: true)
                Label(label("Audio and transcripts stay on this Mac.", "ശബ്ദവും എഴുത്തും ഈ മാക്കിൽ തന്നെ സൂക്ഷിക്കും."), systemImage: "lock.fill")
                Text(label("Setup connects to GitHub, PyPI and Hugging Face and checks each download. Their terms apply. After setup, you can disconnect.",
                           "GitHub, PyPI, Hugging Face എന്നിവയിൽ നിന്ന് ഫയലുകൾ എടുത്ത് പരിശോധിക്കും. അവയുടെ നിബന്ധനകൾ ബാധകമാണ്. അതിനുശേഷം ഇന്റർനെറ്റ് ആവശ്യമില്ല."))
                    .foregroundStyle(.secondary).fixedSize(horizontal: false, vertical: true)
                if setup.running != nil {
                    TimelineView(.periodic(from: .now, by: 1)) { _ in
                        let fraction = PreviewSetup.fraction
                        ProgressView(value: fraction) {
                            HStack { Text(setup.status); Spacer(); Text(fraction, format: .percent).monospacedDigit() }
                        }
                    }
                    Button(label("Stop setup", "നിർത്തുക")) { setup.stop() }.disabled(setup.stopped)
                } else {
                    if setup.failed {
                        Text(label("Setup didn’t finish. Check your connection and free space, then retry. Verified downloads will be reused.",
                                   "പൂർത്തിയായില്ല. ഇന്റർനെറ്റും സ്ഥലവും പരിശോധിച്ച് വീണ്ടും ശ്രമിക്കുക. പരിശോധിച്ച ഫയലുകൾ വീണ്ടും ഉപയോഗിക്കും."))
                            .foregroundStyle(.orange).fixedSize(horizontal: false, vertical: true)
                    }
                    Button {
                        Task { await setup.start() }
                    } label: {
                        Label(setup.failed || setup.stopped ? label("Retry setup", "വീണ്ടും ശ്രമിക്കുക") :
                                label("Download & set up", "ഡൗൺലോഡ് ചെയ്യുക"), systemImage: "arrow.down.circle")
                    }.buttonStyle(.borderedProminent).controlSize(.large)
                }
            }
            .padding(42).frame(minWidth: 540, maxWidth: 620, minHeight: 510)
            .onReceive(NotificationCenter.default.publisher(for: NSApplication.willTerminateNotification)) { _ in setup.stop() }
        }
    }
}
