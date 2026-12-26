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
        print("Review checks passed")
    }
}
