# Lesson 3: Functions, modules, error handling
# Run:  python 00-python-basics/03_functions.py

# def = function banana
def greet(name):
    return f"Hello {name}!"

print(greet("Shikha"))

# Default value aur keyword arguments
def make_message(content, role="user"):
    return {"role": role, "content": content}

print(make_message("Hi"))                        # role default "user"
print(make_message("Hello!", role="assistant"))  # role badal diya

# Type hints: optional, but code samajhne mein help karte hain (interview mein bhi achha lagta hai)
def count_words(text: str) -> int:
    return len(text.split())

print(count_words("AI is the future"))

# Built-in modules import karna
import json
import random
from datetime import datetime

data = {"phase": 0, "topics": ["python", "git"]}
as_text = json.dumps(data, indent=2)   # dict -> JSON string (file mein save karne ke liye)
print(as_text)
back = json.loads(as_text)             # JSON string -> dict
print(back["topics"])

print(random.choice(["RAG", "Agents", "ML"]))
print(datetime.now().strftime("%Y-%m-%d %H:%M"))

# try / except: error aaye to program crash na ho
# (API calls fail ho sakti hain: internet, galat key, etc. Isliye ye zaroori hai)
def safe_divide(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        print("Zero se divide nahi kar sakte!")
        return None

print(safe_divide(10, 2))
print(safe_divide(10, 0))

# ✏️ EXERCISE:
# 1. save_chat(messages, filename) function banao jo messages list ko JSON file mein save kare.
#    Hint: with open(filename, "w") as f: json.dump(messages, f, indent=2)
# 2. load_chat(filename) banao jo file padh ke list return kare.
#    File na mile to try/except (FileNotFoundError) se khaali list [] return karo.
