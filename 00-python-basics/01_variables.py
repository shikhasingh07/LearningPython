# Lesson 1: Variables, types, input/output
# Run:  python 00-python-basics/01_variables.py

# Variable = ek naam jisme value store hoti hai. Type batane ki zaroorat nahi.
name = "Shikha"        # str  (text)
age = 25               # int  (number)
height = 5.4           # float (decimal)
is_learning_ai = True  # bool (True / False)

print(name, age, height, is_learning_ai)
print(type(name), type(age))   # type() batata hai kis type ki value hai

# f-string: text ke andar variable daalne ka sabse easy tarika
print(f"Hi {name}, tum {age} saal ki ho aur AI seekh rahi ho: {is_learning_ai}")

# String ke kaam ke methods
msg = "  Hello AI World  "
print(msg.strip())        # aage-peeche ka space hatao
print(msg.lower())        # sab chhote letters
print(msg.strip().split(" "))  # words ki list bana do

# if / elif / else
score = 72
if score >= 80:
    print("Grade A")
elif score >= 60:
    print("Grade B")
else:
    print("Grade C")

# input() user se text leta hai (chatbot mein yahi use hoga!)
user_text = input("Kuch bhi likho: ")
print(f"Tumne likha: {user_text} ({len(user_text)} characters)")

# ✏️ EXERCISE:
# User se naam aur favourite language pucho, phir print karo:
# "Hello <naam>, <language> best hai!"
