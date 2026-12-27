import SwiftUI
import AVFoundation
import UniformTypeIdentifiers

struct Segment: Decodable {
    let start: Double
    let end: Double
    let text: String
    let alternate: String?
    let missed: Bool?
    let reviewFailed: Bool?
    var checkAudio: Bool? = nil
    let malayalam: String?
    let english: String?
    var speaker: Int? = nil
    var overlap: Bool? = nil
    var speakerFailed: Bool? = nil
    var beforeJoin: String? = nil
    var joinsNext: Bool? = nil
}

func clock(_ time: Double) -> String {
    String(format: "%02d:%02d", Int(time)/60, Int(time)%60)
}

enum AudioFailure: Error { case unreadable, limit, inference }

func readAudio(_ url: URL) async throws -> Data {
    let asset = AVURLAsset(url: url)
    guard let track = try await asset.loadTracks(withMediaType: .audio).first else { throw AudioFailure.unreadable }
    let reader = try AVAssetReader(asset: asset)
    let output = AVAssetReaderTrackOutput(track: track, outputSettings: [
        AVFormatIDKey: kAudioFormatLinearPCM, AVSampleRateKey: 16000,
        AVNumberOfChannelsKey: 1, AVLinearPCMBitDepthKey: 16,
        AVLinearPCMIsFloatKey: false, AVLinearPCMIsBigEndianKey: false,
        AVLinearPCMIsNonInterleaved: false])
    guard reader.canAdd(output) else { throw AudioFailure.unreadable }
    reader.add(output)
    guard reader.startReading() else { throw AudioFailure.unreadable }
    var pcm = Data()
    while let sample = output.copyNextSampleBuffer() {
        try Task.checkCancellation()
        guard let buffer = CMSampleBufferGetDataBuffer(sample) else { throw AudioFailure.unreadable }
        let n = CMBlockBufferGetDataLength(buffer)
        if n == 0 { continue }
        if pcm.count+n > 32000*1800 { throw AudioFailure.limit }
        var block = Data(count: n)
        let status = block.withUnsafeMutableBytes {
            CMBlockBufferCopyDataBytes(buffer, atOffset: 0, dataLength: n, destination: $0.baseAddress!)
        }
        guard status == noErr else { throw AudioFailure.unreadable }
        pcm.append(block)
    }
    guard reader.status == .completed && pcm.count >= 3200 else { throw AudioFailure.unreadable }
    return pcm
}

final class Job: @unchecked Sendable {
    let process = Process()
    func run(_ audio: Data, mode: String, adapted: Bool, spelling: Bool, consensus: Bool, speakerCount: Int = 0, show: @escaping (Segment)->Void) throws {
        let base = Bundle.main.resourceURL!
        #if PUBLIC_PREVIEW
        let decoder = "base", corrections = "raw"
        process.environment = PreviewSetup.environment
        process.executableURL = PreviewSetup.python
        #else
        let decoder = adapted ? "adapted" : "base", corrections = spelling ? "spell" : "raw"
        process.executableURL = base.appendingPathComponent("python/bin/python3.12")
        #endif
        process.arguments = ["-I", "-B", base.appendingPathComponent("tools/mac/worker.py").path,
                             mode, decoder, corrections, consensus ? "compare" : "single"] + (speakerCount == 0 ? [] : ["speakers","count=\(speakerCount)"])
        process.currentDirectoryURL = base
        let input = Pipe(), output = Pipe()
        process.standardInput = input
        process.standardOutput = output
        process.standardError = FileHandle.nullDevice
        try Task.checkCancellation()
        try process.run()
        defer { if process.isRunning { process.terminate() } }
        try Task.checkCancellation()
        // A cancelled worker may close its pipe before the entire take is sent.
        _ = fcntl(input.fileHandleForWriting.fileDescriptor, F_SETNOSIGPIPE, 1)
        try input.fileHandleForWriting.write(contentsOf: audio)
        try input.fileHandleForWriting.close()
        var pending = Data()
        while true {
            try Task.checkCancellation()
            let chunk = output.fileHandleForReading.availableData
            if chunk.isEmpty { break }
            pending.append(chunk)
            while let index = pending.firstIndex(of: 10) {
                let line = pending[..<index]
                show(try JSONDecoder().decode(Segment.self, from: line))
                pending.removeSubrange(...index)
            }
        }
        process.waitUntilExit()
        guard process.terminationStatus == 0 else { throw AudioFailure.inference }
    }
}

@MainActor final class Studio: ObservableObject {
    @Published var mode = "both"
    @Published var coverage = false
    @Published var readings: [Segment] = []
    @Published var review = false
    @Published var selected = [Int:String]()

    // Zero disables grouping. -1 asks the detector to estimate a count.
    @Published var speakerCount = 0 {
        didSet { if speakerCount != oldValue { consent = false } }
    }
    var detectSpeakers: Bool { speakerCount != 0 }
    @Published var conversation = false
    @Published var groupedTake = false
    @Published var playingStart: Double?
    var speakerTotal: Int {
        Set(readings.indices.compactMap { index in
            let id = speaker(index)
            return id > 0 && !reading(index).isEmpty ? id : nil
        }).count
    }
    @Published var speakerOverrides = [Int:Int]()
    @Published var showTimes = false
    @Published var splitJoins = Set<Int>()
    @Published var levelWarning = ""
    private var quietTicks = 0
    private var peakTicks = 0
    private var indicator: NSStatusItem?

    func speaker(_ index: Int) -> Int {
        let row = readings[index]
        return speakerOverrides[index] ?? row.speaker ?? (row.overlap == true ? -1 : 0)
    }

    func joinIndex(_ index: Int) -> Int? {
        guard readings[index].beforeJoin != nil else { return nil }
        let left = readings[index].joinsNext == true ? index : index-1
        guard readings.indices.contains(left), readings.indices.contains(left+1),
              readings[left].joinsNext == true, readings[left+1].beforeJoin != nil else { return nil }
        return left
    }

    func reading(_ index: Int) -> String {
        if let value = selected[index] { return value }
        let row = readings[index]
        if let original = row.beforeJoin {
            // Don't show only half a repair, even when cancelling mid-job.
            guard let left = joinIndex(index), !splitJoins.contains(left),
                  selected[left] == nil, selected[left+1] == nil,
                  speaker(left) == speaker(left+1) else { return original }
        }
        return row.text
    }

    func toggleJoin(_ left: Int) {
        guard !busy, readings.indices.contains(left), joinIndex(left) == left,
              text == assembledDraft(), selected[left] == nil, selected[left+1] == nil,
              speaker(left) == speaker(left+1) else { return }
        if !splitJoins.insert(left).inserted { splitJoins.remove(left) }
        text = assembledDraft()
    }

    func assign(_ index: Int, _ number: Int?) {
        guard !busy, readings.indices.contains(index), text == assembledDraft() else { return }
        speakerOverrides[index] = number
        text = assembledDraft()
    }

    func timestamps(_ enabled: Bool) {
        guard !busy, text == assembledDraft() else { return }
        showTimes = enabled
        text = assembledDraft()
    }

    func assembledDraft() -> String {
        readings.enumerated().compactMap { index, row -> String? in
            let value = reading(index)
            guard !value.isEmpty else { return nil }
            let id = speaker(index)
            let label = id > 0 ? "Speaker \(id)\n" : (id < 0 ? "Multiple voices\n" : (groupedTake ? "Unassigned\n" : ""))
            let time = showTimes ? "[\(clock(row.start))] " : ""
            return time + label + value
        }.joined(separator: "\n\n")
    }

    func chooseReading(_ index: Int, _ value: String?) {
        guard !busy, readings.indices.contains(index), text == assembledDraft() else { return }
        let row = readings[index]
        if let value {
            guard !value.isEmpty, [row.alternate,row.malayalam,row.english].contains(value) else { return }
        }
        selected[index] = value
        text = assembledDraft()
    }
    @Published var adapted = false
    @Published var spelling = true
    @Published var consensus = true
    @Published var confirm = false
    @Published var replaceDraft = false
    @Published var consent = false
    @Published var recording = false
    @Published var busy = false
    @Published var waiting = false
    @Published var seconds = 0.0
    @Published var progress = 0.0
    @Published var level = [Double](repeating: 0, count: 68)
    @Published var title = "New recording"
    @Published var status = "Ready"
    @Published var text = ""
    @Published var source: URL?
    @Published var playing = false
    var temporary: URL?
    var recorder: AVAudioRecorder?
    var player: AVAudioPlayer?
    var timer: Timer?
    var task: Task<Void,Never>?
    var job: Job?
    var generation = UUID()

    func resetDraft() {
        readings = []
        selected.removeAll()
        speakerOverrides.removeAll()
        splitJoins.removeAll()
        showTimes = false
        conversation = false
        groupedTake = false
        playingStart = nil
        text = ""
    }

    func cancelJob() {
        generation = UUID()
        task?.cancel()
        if let p = job?.process, p.isRunning { p.terminate() }
        task = nil
        job = nil
        busy = false
        status = "Cancelled · Audio kept until you clear or close"
    }

    func removeIndicator() {
        if let item = indicator { NSStatusBar.system.removeStatusItem(item) }
        indicator = nil
        quietTicks = 0; peakTicks = 0; levelWarning = ""
    }

    func meter(_ peak: Float) {
        quietTicks = peak < -45 ? quietTicks + 1 : 0
        peakTicks = peak > -1 ? 12 : max(0,peakTicks - 1)
        levelWarning = peakTicks > 0 ? "Too loud · Move back" : (quietTicks >= 35 ? "Very quiet · Check the mic" : "")
    }

    func clear() {
        cancelJob()
        resetDraft()
        review = false
        removeIndicator()
        recorder?.stop(); recorder = nil
        timer?.invalidate(); timer = nil
        player?.stop(); player = nil; playing = false
        if let url = temporary { try? FileManager.default.removeItem(at: url) }
        temporary = nil; source = nil; busy = false; recording = false
        waiting = false; consent = false; text = ""; status = "Ready"; title = "New recording"
        seconds = 0; progress = 0; level = .init(repeating: 0, count: 68)
    }

    func visibilityLost() {
        // A permission dialog can return after the window was hidden.
        if waiting { generation = UUID(); waiting = false; consent = false }
        if recording { stop() }
    }

    func start() {
        guard consent, !recording, !busy, !waiting, source == nil else { return }
        waiting = true
        let token = generation
        Task { [self] in
            let approved = await AVCaptureDevice.requestAccess(for: .audio)
            guard token == generation else { return }
            waiting = false
            guard approved, consent else {
                status = "Allow microphone access in System Settings → Privacy & Security."
                return
            }
            do {
                let file = FileManager.default.temporaryDirectory.appendingPathComponent("vartha-\(UUID()).wav")
                temporary = file
                let r = try AVAudioRecorder(url: file, settings: [
                    AVFormatIDKey:kAudioFormatLinearPCM, AVSampleRateKey:16000,
                    AVNumberOfChannelsKey:1, AVLinearPCMBitDepthKey:16])
                r.isMeteringEnabled = true
                guard r.record(forDuration: 1799) else { throw AudioFailure.unreadable }
                recorder = r; recording = true; status = "Recording"; title = "Microphone"
                let item = NSStatusBar.system.statusItem(withLength: NSStatusItem.variableLength)
                item.button?.title = "🔴 Vartha REC"
                indicator = item
                timer = Timer.scheduledTimer(withTimeInterval: 0.1, repeats: true) { [weak self] _ in
                    Task { @MainActor in
                        guard let self, let r = self.recorder else { return }
                        if !r.isRecording { self.stop(); return }
                        self.seconds = r.currentTime
                        self.indicator?.button?.title = "🔴 Vartha REC " + clock(self.seconds)
                        r.updateMeters()
                        self.meter(r.peakPower(forChannel: 0))
                        self.level.removeFirst()
                        self.level.append(min(1,pow(10,Double(r.averagePower(forChannel: 0))/40)))
                    }
                }
            } catch { clear(); status = "Could not start the microphone. Check the input device." }
        }
    }

    func stop() {
        guard recording, let url = temporary else { return }
        recorder?.stop(); recorder = nil; timer?.invalidate(); timer = nil
        removeIndicator()
        consent = false; recording = false; source = url
        transcribe()
    }

    func choose() {
        let panel = NSOpenPanel()
        panel.allowedContentTypes = [.audio]
        guard panel.runModal() == .OK, let file = panel.url else { return }
        clear(); source = file; title = file.lastPathComponent
        transcribe()
    }

    func transcribe() {
        guard !busy, let url = source else { return }
        player?.stop(); timer?.invalidate(); playing = false
        resetDraft()
        groupedTake = detectSpeakers
        conversation = groupedTake
        showTimes = groupedTake
        progress = 0; busy = true; status = "Reading audio…"
        let current = Job(), token = UUID(), count = speakerCount, language = mode, tuned = adapted, spell = spelling, compare = mode == "both" ? coverage : (consensus && mode == "ml")
        generation = token; job = current
        task = Task.detached { [weak self] in
            do {
                let pcm = try await readAudio(url)
                let duration = Double(pcm.count)/32000
                DispatchQueue.main.async { [weak self] in
                    guard let self, self.generation == token else { return }
                    self.seconds = duration; self.status = count != 0 ? "Checking speakers and transcribing…" : "Transcribing on this Mac…"
                }
                try current.run(pcm,mode: language,adapted: tuned,spelling: spell, consensus: compare, speakerCount: count) { [weak self] segment in
                    DispatchQueue.main.async { [weak self] in
                        guard let self, self.generation == token else { return }
                        self.readings.append(segment)
                        self.text = self.assembledDraft()
                        self.progress = min(1,segment.end/duration)
                    }
                }
                DispatchQueue.main.async { [weak self] in
                    guard let self, self.generation == token else { return }
                    self.busy = false; self.job = nil
                    self.status = self.text.isEmpty ? "No speech detected" :
                        (self.readings.first?.speakerFailed == true ? "Assign speakers manually in Review audio" :
                            (count != 0 ? "Draft ready · Check speaker guesses and words" : "Draft ready · Check against the audio"))
                }
            } catch {
                let message: String
                switch error {
                case AudioFailure.limit: message = "Choose a recording under 30 minutes."
                case AudioFailure.unreadable: message = "Cannot read this recording. Try a WAV or M4A."
                default: message = "Transcription failed. Check the app bundle and try again."
                }
                DispatchQueue.main.async { [weak self] in
                    guard let self, self.generation == token else { return }
                    self.busy = false; self.job = nil; self.status = message
                }
            }
        }
    }

    func play(_ segment: Segment? = nil) {
        if playing {
            player?.stop(); timer?.invalidate(); playing = false
            let previous = playingStart
            playingStart = nil
            if segment == nil || previous == segment?.start { return }
        }
        guard let source else { return }
        player = try? AVAudioPlayer(contentsOf: source)
        let padding = segment?.beforeJoin == nil ? 0.0 : 1.5
        player?.currentTime = max(0,(segment?.start ?? 0) - padding)
        playing = player?.play() == true
        guard playing else { status = "Cannot play this file."; return }
        playingStart = segment?.start
        timer?.invalidate()
        timer = Timer.scheduledTimer(withTimeInterval: 0.08, repeats: true) { [weak self] t in
            Task { @MainActor in
                guard self?.timer === t else { return }
                if let segment, let player = self?.player, player.currentTime >= segment.end + padding {
                    player.stop()
                }
                if self?.player?.isPlaying != true { self?.playing = false; self?.playingStart = nil; t.invalidate() }
            }
        }
    }

    func saveAudio() {
        guard !recording, let url = temporary, source == url else { return }
        let panel = NSSavePanel()
        panel.allowedContentTypes = [.wav]
        panel.nameFieldStringValue = "Vartha.wav"
        panel.message = "Save only with everyone’s agreement. Choose a private folder."
        if panel.runModal() == .OK, let destination = panel.url, destination != url {
            do {
                try Data(contentsOf: url).write(to: destination, options: .atomic)
                status = "Saved a copy of the recording"
            } catch { status = "Unable to save audio." }
        }
    }

    func writeTranscript(to url: URL) throws {
        try text.write(to: url,atomically: true,encoding: .utf8)
    }

    func save() {
        let panel = NSSavePanel()
        panel.allowedContentTypes = [.plainText]; panel.nameFieldStringValue = "Vartha.txt"
        if panel.runModal() == .OK, let url = panel.url {
            do { try writeTranscript(to:url); status = "Saved text" }
            catch { status = "Unable to save text." }
        }
    }
}

struct ReviewChoices: View {
    @ObservedObject var studio: Studio
    let index: Int
    let row: Segment
    let editable: Bool
    let ml: Bool

    @ViewBuilder func choice(_ title: String, _ value: String?) -> some View {
        if let value, !value.isEmpty, value != row.text {
            VStack(alignment:.leading,spacing:6) {
                HStack {
                    Text(title).font(.headline)
                    Spacer()
                    if studio.selected[index] == value {
                        Label(ml ? "തിരഞ്ഞെടുത്തു" : "Selected",systemImage:"checkmark.circle.fill")
                            .foregroundStyle(.green)
                    } else {
                        Button(ml ? "ഈ ഭാഗം മാറ്റുക" : "Use for this section") {
                            studio.chooseReading(index,value)
                        }.buttonStyle(.bordered).disabled(!editable)
                    }
                }
                Text(value).font(.system(size:16)).textSelection(.enabled)
            }.padding(10).background(.quaternary,in:RoundedRectangle(cornerRadius:10))
        }
    }

    var body: some View {
        if studio.selected[index] != nil {
            Button(ml ? "ആദ്യ വായനയിലേക്ക് മടങ്ങുക" : "Restore original") {
                studio.chooseReading(index,nil)
            }.buttonStyle(.bordered).disabled(!editable)
        }
        choice(ml ? "മലയാളം മാത്രം" : "Malayalam only",row.malayalam)
        choice(ml ? "ഇംഗ്ലീഷ് മാത്രം" : "English only",row.english)
        if row.alternate != row.malayalam && row.alternate != row.english {
            choice(ml ? "മറ്റൊരു വായന" : "Alternate reading",row.alternate)
        }
    }
}

struct SpeakerMenu: View {
    @ObservedObject var studio: Studio
    let index: Int
    let ml: Bool

    var body: some View {
        let id = studio.speaker(index)
        Menu {
            Button(ml ? "ആദ്യ ക്രമീകരണം" : "Reset label") { studio.assign(index,nil) }
            Button(ml ? "തിരിച്ചറിഞ്ഞില്ല" : "Unassigned") { studio.assign(index,0) }
            Button(ml ? "പലരും" : "Multiple voices") { studio.assign(index,-1) }
            Divider()
            ForEach(1...max(12,studio.readings.compactMap(\.speaker).max() ?? 0),id:\.self) { n in
                Button("Speaker \(n)") { studio.assign(index,n) }
            }
        } label: {
            Text(id > 0 ? "Speaker \(id)" : id < 0 ? (ml ? "പലരും" : "Multiple voices") :
                (ml ? "ആരാണ്?" : "Add speaker"))
                .font(.headline)
        }.menuStyle(.borderlessButton).fixedSize()
    }
}

struct Conversation: View {
    @ObservedObject var studio: Studio
    let ml: Bool

    func accent(_ id: Int) -> Color {
        let palette = [Color(red:0.03,green:0.37,blue:0.31),Color(red:0.24,green:0.28,blue:0.65),
                       Color(red:0.63,green:0.29,blue:0.1),Color(red:0.56,green:0.19,blue:0.43)]
        return id > 0 ? palette[(id-1)%palette.count] : .secondary
    }

    var body: some View {
        VStack(spacing:0) {
            HStack(spacing:12) {
                let n = studio.speakerTotal
                Label(ml ? "\(n) പേർ" : n == 1 ? "1 speaker" : "\(n) speakers",systemImage:"person.2")
                    .font(.headline)
                Text(ml ? "കേട്ട് നമ്പർ ഉറപ്പാക്കുക" : "Check each label against the audio")
                    .foregroundStyle(.secondary)
                Spacer()
                Toggle(ml ? "സമയം ചേർക്കുക" : "Export timestamps",
                       isOn:Binding(get:{ studio.showTimes },set:{ studio.timestamps($0) }))
                    .disabled(studio.busy)
            }.padding(.horizontal,20).padding(.vertical,12)
            Divider()
            ScrollView {
                LazyVStack(spacing:0) {
                    ForEach(studio.readings.indices,id:\.self) { i in
                        let row = studio.readings[i]
                        let id = studio.speaker(i)
                        let active = studio.playingStart == row.start
                        let value = studio.reading(i)
                        HStack(alignment:.top,spacing:14) {
                            Text(id > 0 ? String(id) : id < 0 ? "+" : "?")
                                .font(.system(size:16,weight:.bold,design:.rounded))
                                .foregroundStyle(accent(id))
                                .frame(width:36,height:36)
                                .background(accent(id).opacity(0.12),in:Circle())
                                .accessibilityHidden(true)
                            VStack(alignment:.leading,spacing:7) {
                                HStack(spacing:12) {
                                    SpeakerMenu(studio:studio,index:i,ml:ml)
                                        .foregroundStyle(accent(id)).disabled(studio.busy)
                                    Text(clock(row.start)+" – "+clock(row.end))
                                        .monospacedDigit().foregroundStyle(.secondary)
                                    if row.checkAudio == true {
                                        Label(ml ? "പരിശോധിക്കുക" : "Check audio",systemImage:"ear")
                                            .foregroundStyle(.orange)
                                    }
                                    Spacer()
                                }
                                Text(value.isEmpty ? (ml ? "എഴുത്തില്ല" : "No text detected") : value)
                                    .font(.system(size:17)).lineSpacing(4).textSelection(.enabled)
                                    .fixedSize(horizontal:false,vertical:true)
                            }
                            Button { studio.play(row) } label: {
                                Image(systemName:active ? "stop.fill" : "play.fill")
                                    .foregroundStyle(accent(id)).frame(width:32,height:32)
                                    .background(accent(id).opacity(0.08),in:Circle())
                            }.buttonStyle(.plain).disabled(studio.busy)
                                .accessibilityLabel((active ? (ml ? "നിർത്തുക" : "Stop") :
                                    (ml ? "കേൾക്കുക" : "Play")) + " " + clock(row.start))
                        }.padding(.horizontal,20).padding(.vertical,14)
                            .background(active ? accent(id).opacity(0.06) : Color.clear)
                        Divider().padding(.leading,70)
                    }
                }
            }
        }.background(.white,in:RoundedRectangle(cornerRadius:16))
            .overlay(RoundedRectangle(cornerRadius:16).stroke(.black.opacity(0.09)))
    }
}

struct Workspace: View {
    @ObservedObject var studio: Studio
    @AppStorage("malayalamInterface") private var malayalam = true
    private static let translations = [
        "New recording": "പുതിയ റെക്കോർഡിങ്",
        "Ready": "തയ്യാർ",
        "Checking speakers and transcribing…": "സംസാരിക്കുന്നവരെ വേർതിരിച്ച് എഴുത്താക്കുന്നു…",
        "Draft ready · Check speaker guesses and words": "കരട് തയ്യാർ · സംസാരിച്ചവരെയും വാക്കുകളും പരിശോധിക്കുക",
        "Assign speakers manually in Review audio": "കേട്ട് പരിശോധിക്കുമ്പോൾ സംസാരിച്ചവരെ തിരഞ്ഞെടുക്കുക",
        "Cancelled · Audio kept until you clear or close": "റദ്ദാക്കി · മായ്ക്കുകയോ അടയ്ക്കുകയോ ചെയ്യുന്നതുവരെ ഓഡിയോ ലഭ്യമാണ്",
        "Saved a copy of the recording": "റെക്കോർഡിങ്ങിന്റെ പകർപ്പ് സേവ് ചെയ്തു",
        "Unable to save audio.": "ഓഡിയോ സേവ് ചെയ്യാനായില്ല.",
        "Save audio": "ഓഡിയോ സേവ് ചെയ്യുക",
        "Too loud · Move back": "ശബ്ദം കൂടുതലാണ് · അകലം കൂട്ടുക",
        "Very quiet · Check the mic": "ശബ്ദം കുറവാണ് · മൈക്ക് പരിശോധിക്കുക",
        "Allow microphone access in System Settings → Privacy & Security.": "System Settings → Privacy & Security തുറന്ന് മൈക്രോഫോൺ അനുവദിക്കുക.",
        "Recording": "റെക്കോർഡ് ചെയ്യുന്നു",
        "Microphone": "മൈക്രോഫോൺ",
        "Could not start the microphone. Check the input device.": "മൈക്രോഫോൺ പ്രവർത്തിക്കുന്നില്ല. ഇൻപുട്ട് ഉപകരണം പരിശോധിക്കുക.",
        "Reading audio…": "ഓഡിയോ വായിക്കുന്നു…",
        "Transcribing on this Mac…": "ഈ മാക്കിൽ ശബ്ദം എഴുത്താക്കുന്നു…",
        "No speech detected": "സംസാരം കണ്ടെത്തിയില്ല",
        "Draft ready · Check against the audio": "കരട് തയ്യാർ · കേട്ട് പരിശോധിക്കുക",
        "Choose a recording under 30 minutes.": "30 മിനിറ്റിൽ താഴെയുള്ള ഓഡിയോ തിരഞ്ഞെടുക്കുക.",
        "Cannot read this recording. Try a WAV or M4A.": "ഓഡിയോ വായിക്കാനായില്ല. WAV അല്ലെങ്കിൽ M4A പരീക്ഷിക്കുക.",
        "Transcription failed. Check the app bundle and try again.": "എഴുത്താക്കാനായില്ല. ആപ്പ് പരിശോധിച്ച് വീണ്ടും ശ്രമിക്കുക.",
        "Cannot play this file.": "ഈ ഫയൽ പ്ലേ ചെയ്യാനായില്ല.",
        "Saved text": "എഴുത്ത് സേവ് ചെയ്തു",
        "Unable to save text.": "സേവ് ചെയ്യാനായില്ല.",
        "Offline · On this Mac": "ഓഫ്‌ലൈൻ · ഈ മാക്കിൽ",
        "Clear": "മായ്ക്കുക",
        "Language": "സംസാരഭാഷ",
        "Malayalam": "മലയാളം",
        "Malayalam + English": "മലയാളം + ഇംഗ്ലീഷ്",
        "English": "ഇംഗ്ലീഷ്",
        "Spelling": "അക്ഷരശുദ്ധി",
        "Tuned Malayalam": "പരിശീലിത മോഡൽ",
        "Compare the trained decoder with the original. Run again after switching.": "പരിശീലിത മോഡൽ പരീക്ഷിക്കാൻ ഇത് ഓണാക്കി വീണ്ടും പ്രവർത്തിപ്പിക്കുക.",
        "Stop and transcribe": "നിർത്തി എഴുത്താക്കുക",
        "Recording · 30 min limit": "റെക്കോർഡ് ചെയ്യുന്നു · പരമാവധി 30 മിനിറ്റ്",
        "Stop": "നിർത്തുക",
        "Play": "കേൾക്കുക",
        "Run again": "വീണ്ടും പ്രവർത്തിപ്പിക്കുക",
        "Record": "റെക്കോർഡ് ചെയ്യുക",
        "Open audio": "ഓഡിയോ തുറക്കുക",
        "Up to 30 min": "പരമാവധി 30 മിനിറ്റ്",
        "Everyone being recorded has agreed to this recording.": "ശബ്ദം റെക്കോർഡ് ചെയ്യപ്പെടുന്ന എല്ലാവരും ഇതിന് സമ്മതം നൽകിയിട്ടുണ്ട്.",
        "Transcript": "സംഭാഷണം",
        "Copy": "പകർത്തുക",
        "Save text": "സേവ് ചെയ്യുക",
        "Listening to the recording…": "ഓഡിയോ പരിശോധിക്കുന്നു…",
        "Record or open audio to create an editable draft.": "തിരുത്താവുന്ന കരട് ലഭിക്കാൻ റെക്കോർഡ് ചെയ്യുകയോ ഓഡിയോ തുറക്കുകയോ ചെയ്യുക.",
        "Check the draft before saving. Clear removes this take and text. Imported files stay untouched.": "സേവ് ചെയ്യുന്നതിനു മുമ്പ് കരട് പരിശോധിക്കുക. മായ്ക്കുമ്പോൾ ഈ റെക്കോർഡും കരടും നീങ്ങും. ഇറക്കുമതി ചെയ്ത ഫയൽ മാറില്ല.",
        "Replace this draft, including edits?": "തിരുത്തലുകൾ ഉൾപ്പെടെ ഈ കരട് മാറ്റണോ?",
        "Cancel": "റദ്ദാക്കുക",
        "Discard this take and draft?": "ഈ റെക്കോർഡും കരടും മായ്ക്കണോ?",
    ]
    private func ui(_ key: String) -> String {
        malayalam ? Self.translations[key] ?? key : key
    }
    let green = Color(red:0.04,green:0.37,blue:0.30)
    var body: some View {
        VStack(alignment:.leading,spacing:20) {
            HStack(spacing:12) {
                Image(systemName:"waveform").font(.system(size:24,weight:.bold))
                    .foregroundStyle(.white).frame(width:46,height:46)
                    .background(green,in:RoundedRectangle(cornerRadius:14))
                Text("Vartha").font(.system(size:29,weight:.bold,design:.rounded))
                Spacer()
                Label(ui("Offline · On this Mac"),systemImage:"lock.fill")
                    .foregroundStyle(green).font(.callout.weight(.medium))
                Button(malayalam ? "English" : "മലയാളം") { malayalam.toggle() }
                    .accessibilityLabel(malayalam ? "Switch interface to English" : "മലയാളത്തിലേക്ക് മാറ്റുക")
                Button(ui("Clear")) { studio.confirm = true }
                    .disabled(studio.source == nil)
            }
            VStack(alignment: .leading, spacing: 10) {
                HStack {
                    Picker(ui("Language"), selection:$studio.mode) {
                        Text(ui("Malayalam")).tag("ml")
                        Text(ui("Malayalam + English")).tag("both")
                        Text(ui("English")).tag("en")
                    }.labelsHidden().pickerStyle(.segmented).frame(maxWidth:420)
                    Spacer()
                    Picker(selection:$studio.speakerCount) {
                        Text(malayalam ? "വേണ്ട" : "Off").tag(0)
                        Text(malayalam ? "സ്വയം കണ്ടെത്തുക" : "Auto").tag(-1)
                        ForEach(2...8,id:\.self) { n in
                            Text(malayalam ? "\(n) പേർ" : "\(n) speakers").tag(n)
                        }
                    } label: {
                        Label(malayalam ? "സംസാരിക്കുന്നവർ" : "Speakers",systemImage:"person.2.fill")
                    }.fixedSize()
                        .help(malayalam ? "അടുത്ത തവണ ഓഡിയോ പരിശോധിക്കുമ്പോൾ മാത്രമേ മാറ്റം വരൂ." :
                              "For the next recording or file. Choose the number of people who speak, or Auto if unsure.")
                }
                if studio.mode != "en" {
                    HStack(spacing: 18) {
                        if studio.mode == "both" {
                            Toggle(malayalam ? "കൂടുതൽ പരിശോധന" : "Extra review", isOn:$studio.coverage)
                                .toggleStyle(.switch)
                                .help(malayalam ? "അടുത്ത തവണ കേട്ട് പരിശോധിക്കുമ്പോൾ മറ്റു വായനകളും കാണാം. കൂടുതൽ സമയമെടുക്കും." : "Slower. Tries shorter cuts for Review audio when no original needs restoring. Does not change the draft.")
                        } else if studio.mode == "ml" {
                            Toggle(malayalam ? "മൂന്ന് തവണ വരെ പരിശോധിക്കുക" : "Compare up to 3 readings", isOn:$studio.consensus)
                                .toggleStyle(.switch)
                                .help(malayalam ? "കൂടുതൽ സമയമെടുക്കാം. മാറ്റിയ ശേഷം വീണ്ടും പ്രവർത്തിപ്പിക്കുക." : "Slower. Run again after changing.")
                        }
                        #if !PUBLIC_PREVIEW
                        Toggle(ui("Spelling"),isOn:$studio.spelling).toggleStyle(.switch)
                        Toggle(ui("Tuned Malayalam"),isOn:$studio.adapted)
                        .toggleStyle(.switch).help(ui("Compare the trained decoder with the original. Run again after switching."))
                        #endif
                    }
                }
            }.disabled(studio.busy || studio.recording || studio.waiting)
            VStack(alignment:.leading,spacing:16) {
                HStack {
                    Circle().fill(studio.recording ? Color.red : Color.mint).frame(width:10,height:10)
                    Text(ui(studio.status)).font(studio.recording ? .title.bold() : .headline).lineLimit(2)
                    Spacer()
                    if studio.recording && !studio.levelWarning.isEmpty {
                        Text(ui(studio.levelWarning)).bold()
                    }
                    Text(clock(studio.seconds)).font(.system(size:studio.recording ? 29 : 21,weight:.medium,design:.monospaced))
                }
                if studio.source == nil {
                GeometryReader { geo in
                    HStack(spacing:3) {
                        ForEach(0..<studio.level.count,id:\.self) { i in
                            Capsule().fill(Color(red:0.71,green:0.93,blue:0.67))
                                .frame(width:max(2,(geo.size.width+3)/68-3),height:4+studio.level[i]*40)
                        }
                    }.frame(height:geo.size.height)
                }.frame(height:46)
                }
                if studio.busy { ProgressView(value:studio.progress).tint(.mint) }
                HStack {
                    if studio.recording {
                        Button { studio.stop() } label: { Label(ui("Stop and transcribe"),systemImage:"stop.fill") }
                            .buttonStyle(.borderedProminent).tint(.red)
                        Spacer()
                        Text(ui("Recording · 30 min limit"))
                    } else if studio.source != nil {
                        Text(studio.temporary == nil ? studio.title : ui(studio.title)).lineLimit(1).truncationMode(.middle)
                        Spacer()
                        if studio.busy {
                            Button(ui("Cancel")) { studio.cancelJob() }
                        } else {
                            if studio.temporary != nil {
                                Button(ui("Save audio")) { studio.saveAudio() }
                            }
                            Button { studio.play() } label: {
                                Label(studio.playing ? ui("Stop") : ui("Play"),systemImage:studio.playing ? "stop.fill":"play.fill")
                            }
                            Button(ui("Run again")) { if studio.text.isEmpty { studio.transcribe() } else { studio.replaceDraft = true } }
                        }
                    } else {
                        Button { studio.start() } label: { Label(ui("Record"),systemImage:"mic.fill") }
                            .buttonStyle(.borderedProminent).tint(green)
                            .disabled(!studio.consent || studio.waiting)
                        Button { studio.choose() } label: { Label(ui("Open audio"),systemImage:"folder") }
                            .disabled(studio.waiting)
                        Spacer()
                        Text(ui("Up to 30 min")).foregroundStyle(.white.opacity(0.8))
                    }
                }.controlSize(.large)
            }.padding(22).foregroundStyle(.white).environment(\.colorScheme,.dark)
                .background(studio.recording ? Color(red:0.56,green:0.05,blue:0.09) : Color(red:0.055,green:0.20,blue:0.19),in:RoundedRectangle(cornerRadius:20))
            if studio.source == nil && !studio.recording {
                Toggle(studio.detectSpeakers
                       ? (malayalam ? "റെക്കോർഡ് ചെയ്യാനും ശബ്ദം അനുസരിച്ച് സംസാരിച്ചവരെ വേർതിരിക്കാനും എല്ലാവരും സമ്മതിച്ചിട്ടുണ്ട്." :
                          "Everyone agreed to recording and grouping voices by speaker on this Mac.")
                       : ui("Everyone being recorded has agreed to this recording."),isOn:$studio.consent)
                    .disabled(studio.waiting)

            }
            HStack {
                Text(ui("Transcript")).font(.title2.bold())
                if !studio.readings.isEmpty && !studio.busy {
                    Picker(ui("Transcript"),selection:$studio.conversation) {
                        Text(malayalam ? "സംഭാഷണം" : "Speakers").tag(true)
                            .disabled(studio.text != studio.assembledDraft())
                        Text(malayalam ? "തിരുത്തുക" : "Edit text").tag(false)
                    }.labelsHidden().pickerStyle(.segmented).frame(width:180)
                }
                Spacer()
                if !studio.busy && !studio.readings.isEmpty {
                    let gaps = studio.readings.filter { $0.missed == true }.count
                    Button {
                        if studio.playing { studio.play() }
                        studio.review = true
                    } label: {
                        Label(malayalam ? "കേട്ട് പരിശോധിക്കുക" : "Review audio", systemImage:"waveform")
                    }
                    if gaps > 0 {
                        Text(malayalam ? "\(gaps) ഭാഗങ്ങളിൽ എഴുത്തില്ല" : "\(gaps) empty sections")
                            .foregroundStyle(.orange)
                    }
                }
                Button { NSPasteboard.general.clearContents()
                    NSPasteboard.general.setString(studio.text,forType:.string) } label: {
                    Label(ui("Copy"),systemImage:"doc.on.doc")
                }.disabled(studio.text.isEmpty || studio.busy)
                Button { studio.save() } label: { Label(ui("Save text"),systemImage:"square.and.arrow.down") }
                    .disabled(studio.text.isEmpty || studio.busy)
            }
            if studio.conversation && !studio.readings.isEmpty {
                Conversation(studio:studio,ml:malayalam)
            } else {
            ZStack(alignment:.topLeading) {
                TextEditor(text:$studio.text).font(.system(size:18)).lineSpacing(7)
                    .autocorrectionDisabled(true)
                    .scrollContentBackground(.hidden).padding(13)
                    .disabled(studio.busy || studio.source == nil)
                if studio.text.isEmpty {
                    Text(studio.busy ? ui("Listening to the recording…") : ui("Record or open audio to create an editable draft."))
                        .foregroundStyle(.secondary).padding(18).allowsHitTesting(false)
                }
            }.background(.white,in:RoundedRectangle(cornerRadius:16))
                .overlay(RoundedRectangle(cornerRadius:16).stroke(.black.opacity(0.09)))
            }
            Text(ui("Check the draft before saving. Clear removes this take and text. Imported files stay untouched."))
                .foregroundStyle(.secondary).font(.callout)
        }.padding(26).frame(minWidth:860,minHeight:690)
            .background(Color(red:0.955,green:0.966,blue:0.954)).tint(green)
            .preferredColorScheme(.light)
            .sheet(isPresented:$studio.review, onDismiss: {
                if studio.playing { studio.play() }
            }) {
                VStack(alignment:.leading,spacing:14) {
                    HStack {
                        Text(malayalam ? "കേട്ട് പരിശോധിക്കുക" : "Review audio").font(.title2.bold())
                        Spacer()
                        Button(malayalam ? "മടങ്ങുക" : "Done") { studio.review = false }.keyboardShortcut(.cancelAction)
                    }
                    let editable = studio.text == studio.assembledDraft()
                    HStack {
                        Toggle(malayalam ? "സമയം ചേർക്കുക" : "Timestamps", isOn:Binding(
                            get:{ studio.showTimes }, set:{ studio.timestamps($0) }))
                            .disabled(!editable)
                        Spacer()
                        Text(malayalam ? "ആരാണ് സംസാരിച്ചതെന്ന് കേട്ട് ഉറപ്പാക്കുക." : "Speaker labels are estimates. Listen to check each turn.")
                            .foregroundStyle(.secondary)
                    }
                    if editable {
                        Text(malayalam ? "മറ്റൊരു വായനയോ സംസാരിച്ച ആളെയോ തിരഞ്ഞെടുക്കാം. ചേർത്ത വാക്കുകൾ രണ്ടായി പിരിയാം." :
                             "Choose a reading or a speaker. Changing one side of a joined word can split it again.")
                    } else {
                        Text(malayalam ? "തിരുത്തലുകൾ സംരക്ഷിക്കാൻ പകരം വയ്ക്കൽ ഓഫാണ്. ആവശ്യമുള്ള വാക്കുകൾ പകർത്താം." : "You edited the draft. Copy individual words here to keep your edits safe.")
                    }
                    List(studio.readings.indices,id:\.self) { i in
                        let row = studio.readings[i]
                        VStack(alignment:.leading,spacing:8) {
                            HStack {
                                Button { studio.play(row) } label: {
                                    Image(systemName:studio.playingStart == row.start ? "stop.fill" : "play.fill")
                                }.buttonStyle(.bordered)
                                .accessibilityLabel((studio.playingStart == row.start ? ui("Stop") : ui("Play"))+" "+clock(row.start))
                                Text(clock(row.start)+" – "+clock(row.end)).monospacedDigit()
                                Spacer()
                                SpeakerMenu(studio:studio,index:i,ml:malayalam)
                                    .disabled(!editable)
                                if row.checkAudio == true {
                                    Label(malayalam ? "കേട്ട് ഉറപ്പാക്കുക" : "Check this section",
                                          systemImage:"ear").foregroundStyle(.orange)
                                }
                            }
                            if let left = studio.joinIndex(i), left == i {
                                HStack {
                                    Text(malayalam ? "അടുത്ത ഭാഗവുമായി ചേരുന്ന വാക്ക് പരിശോധിക്കുക" : "Check the word across this cut")
                                    Spacer()
                                    Button(studio.splitJoins.contains(i) ? (malayalam ? "വീണ്ടും ചേർക്കുക" : "Rejoin word") :
                                            (malayalam ? "രണ്ട് ഭാഗങ്ങളും തിരികെ കൊണ്ടുവരുക" : "Restore both readings")) {
                                        studio.toggleJoin(i)
                                    }.buttonStyle(.bordered)
                                        .disabled(!editable || studio.selected[i] != nil || studio.selected[i+1] != nil ||
                                                  studio.speaker(i) != studio.speaker(i+1))
                                }
                            }
                            let current = studio.reading(i)
                            Text(current.isEmpty ? (malayalam ? "എഴുത്തില്ല · കേട്ട് പരിശോധിക്കുക" : "No text · check audio") : current)
                                .font(.system(size:17)).textSelection(.enabled)
                            if row.reviewFailed == true {
                                Text(malayalam ? "മറ്റൊരു വായന ലഭിച്ചില്ല" : "Could not check this section").foregroundStyle(.orange)
                            }
                            ReviewChoices(studio:studio, index:i, row:row, editable:editable, ml:malayalam)
                        }.padding(.vertical,10)
                    }
                }.padding(22).frame(width:740,height:540)
            }
            .alert(ui("Replace this draft, including edits?"),isPresented:$studio.replaceDraft) {
                Button(ui("Run again")) { studio.transcribe() }
                Button(ui("Cancel"),role:.cancel) {}
            }
            .alert(ui("Discard this take and draft?"),isPresented:$studio.confirm) {
                Button(ui("Clear"),role:.destructive) { studio.clear() }
                Button(ui("Cancel"),role:.cancel) {}
            }
    }
}

final class AppDelegate: NSObject, NSApplicationDelegate {
    func applicationShouldTerminateAfterLastWindowClosed(_ sender: NSApplication) -> Bool { true }
    func applicationDidFinishLaunching(_ notification:Notification) {
        NSApp.activate(ignoringOtherApps:true)
    }
}

struct Vartha: App {
    @NSApplicationDelegateAdaptor(AppDelegate.self) var delegate
    @StateObject private var studio = Studio()
    #if PUBLIC_PREVIEW
    let windowName = "Vartha Preview"
    #else
    let windowName = "Vartha Mixed 7"
    #endif
    var body: some Scene {
        Window(windowName,id:"main") {
            Group {
                #if PUBLIC_PREVIEW
                PreviewRoot(studio:studio)
                #else
                Workspace(studio:studio)
                #endif
            }
                .onDisappear { studio.clear() }
                .onReceive(NotificationCenter.default.publisher(for:NSApplication.didHideNotification)) { _ in
                    studio.visibilityLost()
                }
                .onReceive(NotificationCenter.default.publisher(for:NSWindow.didMiniaturizeNotification)) { note in
                    if (note.object as? NSWindow)?.title == windowName { studio.visibilityLost() }
                }
                .onReceive(NotificationCenter.default.publisher(for:NSApplication.willTerminateNotification)) { _ in studio.clear() }
        }.defaultSize(width:940,height:780)
    }
}

@main struct Launch {
    @MainActor static func main() async {
        let args = CommandLine.arguments
        if args.count == 5 && ["--check-audio","--check-speakers"].contains(args[1]) {
            let labels = args[1] == "--check-speakers"
            do {
                let data = try await readAudio(URL(fileURLWithPath: args[2]))
                var regions = 0, malayalam = 0, latin = 0
                var ids = Set<Int>()
                var end = 0.0, valid = true
                try Job().run(data, mode:args[3], adapted:args[4]=="adapted", spelling:true, consensus:args[4]=="compare", speakerCount:labels ? -1 : 0) { segment in
                    valid = valid && end == segment.start && segment.end > end && segment.speakerFailed != true
                    end = segment.end
                    if let speaker = segment.speaker { ids.insert(speaker) }
                    regions += 1
                    malayalam += segment.text.unicodeScalars.filter { (0xD00...0xD7F).contains($0.value) }.count
                    latin += segment.text.unicodeScalars.filter { (65...90).contains($0.value) || (97...122).contains($0.value) }.count
                }
                print("segments",regions,"Malayalam",malayalam,"Latin",latin)
                if labels { print("speaker groups",ids.count) }
                valid = valid && end == Double(data.count)/32000 && (!labels || !ids.isEmpty)
                exit(valid && regions>0 && malayalam+latin>0 ? 0 : 1)
            } catch { print("Offline verification failed",type(of:error)); exit(1) }
        }
        Vartha.main()
    }
}
