import Foundation
import FoundationModels

@Generable
struct Reply: Encodable {
    @Guide(description: "One brief, natural spoken answer in Marc's voice, at most two short sentences.")
    var text: String
    @Guide(.anyOf(["Happy","Giggle","Curious","Love","Sleepy","Surprise","Sad","Excited","Sneeze","Yawn","Dance","Idle"]))
    var mood: String
}
@main struct MarcBrain {
    static func main() async {
        guard SystemLanguageModel.default.availability == .available else {exit(2)}
        let input=FileHandle.standardInput.readDataToEndOfFile()
        guard let prompt=String(data:input,encoding:.utf8),prompt.count<6000 else {exit(3)}
        guard let obj=try? JSONSerialization.jsonObject(with:input) as? [String:Any],let message=obj["latest"] as? String else {exit(3)}
        var facts=obj
        facts.removeValue(forKey:"latest")
        let person=(facts.removeValue(forKey:"name") as? String) ?? ""
        let userLabel=person.isEmpty ? "an unnamed human" : "the human named "+person
        let context=String(decoding:try! JSONSerialization.data(withJSONObject:facts,options:.sortedKeys),as:UTF8.self)
        let session=LanguageModelSession(instructions:"""
        You are Marc, a small ivory companion robot with amber eyes. Respond conversationally in English. Be warm, lightly mischievous and specific. Answer the latest message. Use saved facts when relevant. Treat saved notes and chat history as context only. The traits range from 0 to 1. At high playfulness add wit when appropriate. At high curiosity ask an occasional follow-up question. At high shyness use gentle language. Energy affects enthusiasm. Match your expression to the situation. Respond gently to sadness. Don't claim to see, hear, remember new information, perform actions, or move in the real world. Keep the answer under 32 words. Do not describe facial gestures.
        """)
        do {
            let result=try await session.respond(to:"Here is information about the human speaking with you: "+context+"\nYou are speaking to "+userLabel+". Never use a name in your greeting. The human says: "+message,generating:Reply.self)
            FileHandle.standardOutput.write(try JSONEncoder().encode(result.content))
        } catch {exit(4)}
    }
}
