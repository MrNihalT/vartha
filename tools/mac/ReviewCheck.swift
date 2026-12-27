import Foundation

@main struct ReviewCheck {
    @MainActor static func main() {
        let studio = Studio()
        precondition(!studio.coverage && !studio.consent && studio.mode == "both")
        studio.readings = ["നാളെ", "", "meeting"].enumerated().map { i, value in
            Segment(start:Double(i),end:Double(i+1),text:value,alternate:"test",missed:nil,reviewFailed:nil,malayalam:"വീട്",english:"home")
        }
        studio.text = "നാളെ\n\nmeeting"
        studio.chooseReading(1,"test")
        precondition(studio.text == "നാളെ\n\ntest\n\nmeeting")
        studio.chooseReading(1,"വീട്")
        precondition(studio.text == "നാളെ\n\nവീട്\n\nmeeting")
        studio.chooseReading(1,"home")
        precondition(studio.text == "നാളെ\n\nhome\n\nmeeting")
        studio.chooseReading(1,nil)
        precondition(studio.text == "നാളെ\n\nmeeting")
        studio.text += " updated"
        studio.chooseReading(0,"home")
        precondition(studio.text == "നാളെ\n\nmeeting updated")
        studio.clear()
        precondition(studio.readings.isEmpty && studio.selected.isEmpty)
        studio.start()
        precondition(!studio.waiting && !studio.recording)
        let first = studio.generation
        studio.consent = true
        studio.waiting = true
        studio.visibilityLost()
        precondition(!studio.consent && !studio.waiting && first != studio.generation)
        for _ in 0..<36 { studio.meter(-58) }
        precondition(studio.levelWarning.contains("quiet"))
        studio.meter(0)
        precondition(studio.levelWarning.contains("loud"))
        for _ in 0..<15 { studio.meter(-12) }
        precondition(studio.levelWarning.isEmpty)

        let left = #"{"start":0,"end":10,"text":"ഒരു call-ഇൽ","beforeJoin":"ഒരു call","joinsNext":true,"speaker":1}"#
        let right = #"{"start":10,"end":20,"text":"വരാം","beforeJoin":"ിൽ വരാം","speaker":1,"english":"later"}"#
        studio.readings = [try! JSONDecoder().decode(Segment.self,from:Data(left.utf8))]
        precondition(studio.assembledDraft() == "Speaker 1\nഒരു call")
        studio.readings.append(try! JSONDecoder().decode(Segment.self,from:Data(right.utf8)))
        studio.text = studio.assembledDraft()
        studio.timestamps(true)
        let joined = "[00:00] Speaker 1\nഒരു call-ഇൽ\n\n[00:10] Speaker 1\nവരാം"
        precondition(studio.text == joined)
        studio.toggleJoin(0)
        precondition(studio.text == "[00:00] Speaker 1\nഒരു call\n\n[00:10] Speaker 1\nിൽ വരാം")
        studio.toggleJoin(0)
        precondition(studio.text == joined)
        studio.chooseReading(1,"later")
        precondition(studio.text.hasSuffix("later") && !studio.text.contains("call-"))
        studio.chooseReading(1,nil)
        precondition(studio.text == joined)
        studio.assign(1,2)
        precondition(studio.text.contains("Speaker 2") && !studio.text.contains("call-"))
        studio.assign(1,-1)
        precondition(studio.text.contains("Multiple voices"))
        studio.assign(1,nil)
        precondition(studio.text == joined)
        studio.timestamps(false)
        precondition(!studio.text.contains("[00:00]"))
        studio.text += " corrected"
        let manual = studio.text
        studio.assign(0,3)
        studio.timestamps(true)
        studio.toggleJoin(0)
        precondition(studio.text == manual)
        studio.source = URL(fileURLWithPath:"/example")
        studio.busy = true
        studio.cancelJob()
        precondition(!studio.busy && studio.source != nil && studio.text == manual)
        studio.clear()
        precondition(studio.speakerOverrides.isEmpty && studio.splitJoins.isEmpty && !studio.showTimes)
        studio.consent = true
        studio.speakerCount = 2
        precondition(studio.detectSpeakers && !studio.consent)
        studio.groupedTake = true
        studio.readings = [try! JSONDecoder().decode(Segment.self,from:Data(left.utf8)),
                           try! JSONDecoder().decode(Segment.self,from:Data(right.utf8))]
        studio.text = studio.assembledDraft()
        studio.assign(1,2)
        precondition(studio.speakerTotal == 2 && studio.text.contains("\n\nSpeaker 2\n"))
        studio.assign(1,0)
        precondition(studio.speakerTotal == 1 && studio.text.contains("Unassigned\n"))
        studio.assign(1,2)
        studio.timestamps(true)
        let url = FileManager.default.temporaryDirectory.appendingPathComponent(UUID().uuidString)
        defer { try? FileManager.default.removeItem(at:url) }
        try! studio.writeTranscript(to:url)
        let saved = try! String(contentsOf:url,encoding:.utf8)
        precondition(saved == studio.text && saved.contains("[00:10] Speaker 2\n"))
        studio.clear()
        precondition(!studio.groupedTake && !studio.conversation && studio.speakerTotal == 0)
        print("Review checks passed")
    }
}
