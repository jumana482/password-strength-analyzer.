## Output

![Password Strength Analyzer Output](output.png)

Python Password Strength Analyzer

A Python-based command-line application that analyzes password strength using length, unique characters, entropy, and password patterns. It calculates a strength score and provides a clear verdict to help users understand password security.

---

Key Features

- Password strength scoring on a 0–100 scale.
- Password length analysis.
- Unique character detection.
- Entropy calculation.
- Password strength verdict.
- Common password detection.
- Strong password suggestions.
- Simple command-line interface.

---

How the System Works

1. Password Input
   
   Accepts a password from the user through the terminal.

2. Password Checker Module
   
   Analyzes password characteristics, including length and unique characters.

3. Scoring Module
   
   Calculates the password strength score and determines its verdict.

4. Suggestions Module
   
   Generates suggestions to help users create stronger passwords.

Each module is organized separately to improve code readability and maintainability.

---

Project Structure

password-strength/
│
├── common_password.py
├── main.py
├── output.png
├── password_checker.py
├── password_suggestions.py
└── README.md

---

How to Run

1. Ensure Python 3 is installed.
2. Open the project folder in Visual Studio Code.
3. Open the terminal.
4. Run the following command:

python main.py

5. Enter a password when prompted.
6. The program analyzes the password and displays the results.

---

Output

Password Strength Report

=== Password Strength Checker ===

Enter a password to check: **********

--- Password Analysis ---

Length: 10
Unique Characters: 9
Entropy: 65.55 bits
Score: 80 / 100
Verdict: Strong

---

Design Choices

- Modular programming improves readability and maintainability.
- Separate modules organize password checking and suggestions.
- Rule-based scoring provides a structured password evaluation.
- User-friendly output makes password analysis easy to understand.

---

Technologies Used

- Python
- Python Standard Library
- Modular Programming
- Command-Line Interface (CLI)

---

Overview

Weak and predictable passwords can create security risks.

The Python Password Strength Analyzer is designed to evaluate password strength based on different characteristics.

It analyzes the entered password, calculates its strength score, and displays useful information such as password length, unique characters, entropy, and strength verdict.
