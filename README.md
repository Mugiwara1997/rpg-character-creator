# ⚔️ RPG Character Creator

A simple and efficient **Python** script developed to validate rules and create RPG character sheets directly in the terminal.

This project was built as part of the hands-on programming logic and string manipulation challenges for the **freeCodeCamp Scientific Computing with Python Certification**.

---

## 🎯 Features

- **Name Validation:** 
  - Ensures the name is a `string`.
  - Prevents empty names or names longer than 10 characters.
  - Blocks the use of spaces in the name.
- **Attribute Validation (`STR`, `INT`, `CHA`):**
  - Guarantees stat values are integers.
  - Enforces a minimum limit of 1 point and a maximum of 4 points per stat.
  - Validates the total point budget (characters must start with exactly **7 distributed points**).
- **Terminal Interface:**
  - Displays attributes using visual bars formatted with 10 slots (`●` for allocated points and `○` for empty slots).

---

## 💻 Usage Example

When calling the function with valid data:

```python
from main import create_character

# Parameters: (name, strength, intelligence, charisma)
print(create_character('ren', 4, 2, 1))
