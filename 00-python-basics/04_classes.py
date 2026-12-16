# Lesson 4: Classes (OOP)
# Run:  python 00-python-basics/04_classes.py

# Class = blueprint. Object = us blueprint se bani cheez.
# Data (attributes) + kaam (methods) ek jagah.

class Chat:
    def __init__(self, system_prompt: str):
        # __init__ object bante hi chalta hai (JS ka constructor)
        self.system_prompt = system_prompt
        self.messages = []           # har Chat object ki apni memory

    def add(self, role: str, content: str):
        self.messages.append({"role": role, "content": content})

    def history(self):
        for m in self.messages:
            print(f"[{m['role']}] {m['content']}")

    def __len__(self):
        # len(chat) likhne pe ye chalega
        return len(self.messages)


chat = Chat(system_prompt="You are a friendly AI tutor.")
chat.add("user", "Hi!")
chat.add("assistant", "Hello! Aaj kya seekhna hai?")
chat.history()
print("Total messages:", len(chat))

# Do alag objects = do alag memory
chat2 = Chat("You are a strict interviewer.")
chat2.add("user", "Mujhe interview do")
print(len(chat), len(chat2))   # 2 1


# Inheritance: purani class ko extend karna
class LimitedChat(Chat):
    def __init__(self, system_prompt: str, max_messages: int = 4):
        super().__init__(system_prompt)    # parent ka __init__ chalao
        self.max_messages = max_messages

    def add(self, role: str, content: str):
        super().add(role, content)
        # purane messages hatao taaki memory limit mein rahe
        # (LLMs ki bhi "context window" limit hoti hai, Phase 1 mein padhenge)
        self.messages = self.messages[-self.max_messages:]


small = LimitedChat("Tutor", max_messages=2)
for text in ["one", "two", "three"]:
    small.add("user", text)
small.history()   # sirf "two" aur "three" bachenge

# ✏️ EXERCISE:
# Chat class mein ek method add karo: last_user_message()
# jo sabse aakhri "user" message ka content return kare (na ho to None).
