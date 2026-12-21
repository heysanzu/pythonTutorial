class TextEditor:
    def __init__(self):
        self.text = ""
        self.history = []

    def run(self, command):
        command.do(self)
        self.history.append(command)

    def undo(self):
        if self.history:
            self.history.pop().undo(self)

class Write:
    def __init__(self, value):
        self.value = value

    def do(self, editor):
        editor.text += self.value

    def undo(self, editor):
        editor.text = editor.text[: -len(self.value)]

editor = TextEditor()
editor.run(Write("Hello"))
editor.run(Write(" World"))
print(editor.text)
editor.undo()
print(editor.text)

TRANSITIONS = {
    ("idle", "play"): "playing",
    ("playing", "pause"): "paused",
    ("paused", "play"): "playing",
    ("playing", "stop"): "idle",
    ("paused", "stop"): "idle",
}

state = "idle"
for action in ("play", "pause", "play", "stop", "pause"):
    new_state = TRANSITIONS.get((state, action))
    print(f"{state:<8} --{action}--> {new_state or 'invalid action'}")
    state = new_state or state
