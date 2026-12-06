# 🔐 PassGuard v3.0

**PassGuard** is a beginner-friendly Python CLI tool that evaluates password strength and checks whether passwords have appeared in known data breaches.

The project combines password strength analysis with privacy-preserving breach detection using the Have I Been Pwned (HIBP) Pwned Passwords API and k-anonymity.

## Features

### Password Strength Analysis

- Checks password length.
- Detects lowercase and uppercase letters.
- Checks for digits and special characters.
- Calculates a password strength score (0–6).
- Classifies passwords as Weak, Medium, or Strong.
- Estimates password entropy in bits.
- Detects exact common passwords using a local password list.
- Detects common words within passwords.
- Identifies year patterns (e.g. 2024).
- Detects keyboard sequences (e.g. qwerty, 1234).
- Detects repeated characters.
- Provides recommendations to improve password strength.
- Uses `getpass` to hide password input while typing.

### Breach Detection (New in v3.0)

- Calculates SHA-1 hashes locally using Python's `hashlib`.
- Splits hashes into a 5-character prefix and a 35-character suffix.
- Integrates the Have I Been Pwned Pwned Passwords Range API.
- Uses k-anonymity to reduce disclosure of password information.
- Sends only the first 5 characters of the SHA-1 hash to HIBP.
- Compares returned hash suffixes locally.
- Reports how many times a password appears in the Pwned Passwords dataset.
- Handles timeouts, connection errors, and HTTP errors gracefully.

## Technologies Used

- Python 3
- `hashlib` — SHA-1 hashing
- `requests` — HTTP requests and API integration
- `string` — character classification
- `math` — entropy estimation
- `re` — pattern detection
- `getpass` — hidden password input
- `pytest` — automated testing
- `unittest.mock` — mocking network requests during tests
- Have I Been Pwned Pwned Passwords API

## Installation and Usage

1. Clone the repository:

```bash
git clone https://github.com/albertsec/PassGuard.git
```

2. Navigate to the project directory:

```bash
cd PassGuard
```

3. Create and activate a virtual environment (recommended):

Windows PowerShell:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

Linux / macOS:

```bash
python -m venv .venv
source .venv/bin/activate
```

4. Install dependencies:

```bash
python -m pip install requests pytest
```

5. Make sure `common_passwords.txt` is present in the project directory.

6. Run PassGuard:

```bash
python passguard.py
```

7. Enter a password when prompted. The password input is hidden while typing.

## How It Works

### 1. Password Strength Analysis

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

### 2. Privacy-Preserving Breach Detection

PassGuard uses the Have I Been Pwned Pwned Passwords Range API to check whether a password appears in known compromised-password datasets.

The process works as follows:

1. The password is hashed locally using SHA-1.
2. The resulting 40-character hash is split into two parts:
   - Prefix: first 5 characters.
   - Suffix: remaining 35 characters.
3. Only the 5-character prefix is sent to the HIBP API over HTTPS.
4. The API returns matching hash suffixes and their occurrence counts.
5. PassGuard compares the local suffix with the returned suffixes.
6. If a match is found, the corresponding occurrence count is displayed.

**The original password and complete SHA-1 hash are never sent to the API.**

This approach uses k-anonymity to reduce the amount of information disclosed during a password check.

Breach detection can return three possible results:

- **FOUND:** A matching password hash was found in the dataset, together with its occurrence count.
- **Not found:** No matching hash was found in the returned dataset.
- **Unavailable:** The API could not be reached or returned an HTTP error.

For more information, see the official [Have I Been Pwned API documentation](https://haveibeenpwned.com/API/v3#PwnedPasswords)

## Automated Testing

The project includes **23 automated tests** written with `pytest`.

The tests cover:

- Password length and character checks.
- Password strength scoring.
- Entropy estimation.
- Common password and predictable pattern detection.
- Breach detection when a password is found.
- Breach detection when a password is not found.
- Timeout handling.
- Connection error handling.
- HTTP error handling.
- Verification that only the 5-character hash prefix is sent to the API.

Network requests are mocked using `unittest.mock.patch`, allowing the tests to run without an internet connection.

To install pytest:

```bash
python -m pip install pytest
```

To run all tests:

```bash
python -m pytest -v
```

**Latest test results: 23 passed.**

## Ethical and Security Notice

This project is designed for educational purposes.

- Only test passwords that you own or are authorized to assess.
- The original password is not transmitted to Have I Been Pwned.
- The API receives only the first five characters of the locally generated SHA-1 hash.
- K-anonymity reduces information disclosure but does not guarantee complete anonymity.
- SHA-1 is used for compatibility with the HIBP Pwned Passwords API. It is not suitable for storing or securely hashing user passwords.
- Password entropy estimates are approximate and do not fully account for all predictable password patterns.
- A password not found in the Pwned Passwords dataset is not guaranteed to have never been exposed.

PassGuard is an educational password analysis tool and does not guarantee password security.

## Project Status

**Version 3.0** — Added privacy-preserving password breach detection using SHA-1, k-anonymity, and the Have I Been Pwned API, together with network error handling and mocked automated tests.

Created as part of the SkillMe Cybersecurity Virtual Internship.