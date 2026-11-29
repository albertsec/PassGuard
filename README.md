# *PassGuard v2.0 🔐*

**PassGuard** is a beginner-friendly Python CLI tool that evaluates password strength based on length, character variety, and predictable patterns.

## Features

- Checks password length.
- Detects lowercase and uppercase letters.
- Checks for digits and special characters.
- Calculates a password strength score.
- Classifies passwords as Weak, Medium, or Strong.
- Estimates password entropy in bits.
- Detects exact common passwords using a local password list.
- Detects common words within passwords.
- Identifies year patterns (e.g. 2024).
- Detects keyboard sequences (e.g. qwerty, 1234).
- Detects repeated characters.
- Provides recommendations to improve password strength.
- Uses `getpass` to hide password input while typing.

## Technologies Used

- Python 3
- `string` module
- `math` module
- `re` module
- `getpass` module
- `pytest` for automated testing

## Installation and Usage

1. Clone the repository:

   ```bash
   git clone https://github.com/albertsec/PassGuard.git
   ```

2. Navigate to the project directory:

   ```bash
   cd PassGuard
   ```

3. Run the program:

   ```bash
   python passguard.py
   ```

4. Enter a password to check its strength.

## How It Works

PassGuard evaluates passwords using the following criteria:

- Length: up to 2 points.
- Lowercase letters: 1 point.
- Uppercase letters: 1 point.
- Digits: 1 point.
- Special characters: 1 point.

**Maximum base score: 6 points.**

The score can be reduced when predictable patterns are detected. Exact matches with common passwords receive a score of 0.

The result is classified as:

- Weak: 0–2 points.
- Medium: 3–4 points.
- Strong: 5–6 points.

PassGuard also estimates password entropy in bits using password length and character pool size.

## Automated Testing

The project includes 18 automated tests written with `pytest`.

To install pytest:

```bash
python -m pip install pytest
```

To run the tests:

```bash
python -m pytest -v
```

## Ethical and Legal Notice

This project is designed for educational purposes and runs locally on your own machine.

Never scan, attack, or test systems that you do not own or have explicit permission to assess. Unauthorized security testing may be illegal.

**Important:** PassGuard provides a basic password-strength estimate. Entropy calculations are approximate and do not fully account for predictable password patterns. It does not check whether passwords have been exposed in data breaches or guarantee password security.

## Project Status

Version 2.0 — Improved password analysis, pattern detection, entropy estimation, and automated testing.

Created as part of the SkillMe Cybersecurity Virtual Internship.