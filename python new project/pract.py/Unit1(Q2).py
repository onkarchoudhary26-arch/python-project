#Text Forensics & Password Policy Auditor
#Strings, Slicing, Methods & Conditional Logic

text = input("Enter a paragraph: ")
password = input("Enter a password: ")

print("\n===== TEXT FORENSICS REPORT =====")

# 1. Word and Sentence Count
words = text.split()
print("Word Count:", len(words))

sentences = text.count('.') + text.count('!') + text.count('?')
if text.strip() and text.strip()[-1] not in ".!?":
    sentences += 1
print("Sentence Count:", sentences)

# 2. Character Breakdown
upper = lower = digits = special = spaces = 0

for ch in text:
    if ch.isupper():
        upper += 1
    elif ch.islower():
        lower += 1
    elif ch.isdigit():
        digits += 1
    elif ch.isspace():
        spaces += 1
    else:
        special += 1

print("Uppercase:", upper)
print("Lowercase:", lower)
print("Digits:", digits)
print("Special Symbols:", special)
print("Spaces:", spaces)

# 3. Palindrome Words
print("Palindrome Words:")

for word in words:
    w = word.strip(".,!?").lower()
    if len(w) > 1 and w == w[::-1]:
        print(word)

# 4. Reversed Words
print("Reversed Words:")

for word in words:
    print(word[::-1], end=" ")

# 5. Masked Preview
print("\nMasked Preview:")

for word in words:
    if "@" in word:
        parts = word.split("@")
        print(parts[0][:1] + "***@" + parts[1], end=" ")
    elif word.isdigit() and len(word) == 10:
        print("******" + word[-4:], end=" ")
    else:
        print(word, end=" ")

# 6. Password Strength
print("\n\n===== PASSWORD AUDIT =====")

score = 0

if len(password) >= 10:
    score += 1
    print("Length >= 10: Pass")
else:
    print("Length >= 10: Fail")

if any(c.isupper() for c in password) and any(c.islower() for c in password):
    score += 1
    print("Mixed Case: Pass")
else:
    print("Mixed Case: Fail")

if any(c.isdigit() for c in password):
    score += 1
    print("Digit: Pass")
else:
    print("Digit: Fail")

if any(not c.isalnum() and not c.isspace() for c in password):
    score += 1
    print("Symbol: Pass")
else:
    print("Symbol: Fail")

if " " not in password and password != "":
    score += 1
    print("No Spaces: Pass")
else:
    print("No Spaces: Fail")

print("\nPassword Strength Score:", score, "/5")

if score == 5:
    print("Strength: Strong")
elif score >= 3:
    print("Strength: Medium")
else:
    print("Strength: Weak")