# Lesson 2: List, Dict, Loops
# Run:  python 00-python-basics/02_lists_dicts.py

# ---------- LIST: order mein items ka collection (JS array jaisa) ----------
topics = ["Python", "LLM", "RAG"]
topics.append("Agents")         # end mein add
print(topics)
print(topics[0], topics[-1])    # pehla aur aakhri item
print(len(topics))              # kitne items

for topic in topics:            # loop
    print("Seekhna hai:", topic)

# topics[4:]      # index 4 se end tak
# topics[::4]     # har 4th: 0, 4, 8...
# topics[4::4]    # 4 se shuru, phir har 4th: 4, 8, 12...
for i, topic in enumerate(topics[::2], start=1):   # number ke saath loop
    print(i, topic)

# ---------- DICT: key -> value (JS object jaisa) ----------
student = {"name": "Shikha", "phase": 0, "skills": ["HTML", "JS"]}
print(student["name"])
student["phase"] = 1                  # value change
student["goal"] = "AI Engineer"       # nayi key add
print(student.get("city", "N/A"))     # key na ho to default value

for key, value in student.items():
    print(key, "=>", value)

# ---------- ⭐ YE SABSE IMPORTANT HAI ----------
# LLM APIs ko conversation aise bhejte hain: list of dicts.
# Project 1 (chatbot) ka "memory" bas yahi list hai!
messages = []
messages.append({"role": "user", "content": "Hi, RAG kya hai?"})
messages.append({"role": "assistant", "content": "RAG = Retrieval Augmented Generation..."})
messages.append({"role": "user", "content": "Example do"})

for m in messages:
    print(f"[{m['role']}] {m['content']}")

# List comprehension: ek line mein nayi list banana
user_msgs = [m["content"] for m in messages if m["role"] == "user"]
print("Sirf user ke messages:", user_msgs)

# ✏️ EXERCISE:
# Ek loop banao jo baar-baar input() le aur har text ko
# {"role": "user", "content": text} bana ke messages mein daale.
# "exit" likhne pe loop band ho aur saare messages print ho jaye.
# (Hint: while True: ... break)
