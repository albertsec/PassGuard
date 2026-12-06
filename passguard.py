import string
import math
import re
import hashlib
import requests
from getpass import getpass


def check_length(pw):
    if len(pw) < 8:
        return 0
    elif len(pw) < 12:
        return 1
    else:
        return 2


def check_lowercase(pw):
    for char in pw:
        if char.islower():
            return True
    return False


def check_uppercase(pw):
    for char in pw:
        if char.isupper():
            return True
    return False


def check_digit(pw):
    for char in pw:
        if char.isdigit():
            return True
    return False


def check_symbol(pw):
    for char in pw:
        if char in string.punctuation:
            return True
    return False


def calculate_entropy(pw):
    pool_size = 0

    if check_lowercase(pw):
        pool_size += 26

    if check_uppercase(pw):
        pool_size += 26

    if check_digit(pw):
        pool_size += 10

    if check_symbol(pw):
        pool_size += len(string.punctuation)

    if pool_size == 0:
        return 0

    entropy = len(pw) * math.log2(pool_size)
    return round(entropy, 2)


def calculate_score(pw, common_passwords):
    score = check_length(pw)

    if check_lowercase(pw):
        score += 1

    if check_uppercase(pw):
        score += 1

    if check_digit(pw):
        score += 1

    if check_symbol(pw):
        score += 1

    if is_common_password(pw, common_passwords):
        return 0

    if contains_common_word(pw, common_passwords):
        score -= 1

    if contains_year(pw):
        score -= 1

    if contains_keyboard_sequence(pw):
        score -= 1

    if contains_repeated_characters(pw):
        score -= 1

    return max(0, score)


def get_strength(score):
    if score <= 2:
        return "Weak"
    elif score <= 4:
        return "Medium"
    else:
        return "Strong"


def load_common_passwords():
    with open("common_passwords.txt", "r", encoding="utf-8") as file:
        passwords = set()

        for line in file:
            password = line.strip().lower()

            if password:
                passwords.add(password)

    return passwords


def is_common_password(pw, common_passwords):
    return pw.lower() in common_passwords


def contains_common_word(pw, common_passwords):
    pw = pw.lower()

    for common in common_passwords:
        if len(common) >= 4 and common in pw:
            return True

    return False


def contains_year(pw):
    years = re.findall(r"(?:19|20)\d{2}", pw)
    return len(years) > 0


def contains_keyboard_sequence(pw):
    sequences = [
        # Keyboard horizontal sequences
        "qwerty", "qwert", "werty",
        "asdf", "asdfg", "sdfgh", "dfghj",
        "fghjk", "ghjkl", "zxcv", "zxcvb",
        "xcvb", "yuiop", "uiop",

        # Keyboard reverse sequences
        "ytrewq", "poiuy", "lkjhg",
        "fdsa", "vcxz",

        # Numeric sequences
        "1234", "12345", "123456",
        "2345", "3456", "4567", "5678",
        "6789", "9876", "8765", "7654",
        "6543", "5432", "4321", "3210",

        # Common keyboard patterns
        "1qaz", "2wsx", "3edc",
        "qaz", "wsx", "edc",
        "zaq", "xsw", "cde"
    ]

    pw = pw.lower()

    for sequence in sequences:
        if sequence in pw:
            return True

    return False


def contains_repeated_characters(pw):
    return re.search(r"(.)\1{3,}", pw) is not None


def get_tips(pw):
    tips = []

    if len(pw) < 12:
        tips.append("Use at least 12 characters")

    if not check_lowercase(pw):
        tips.append("Add lowercase letters")

    if not check_uppercase(pw):
        tips.append("Add uppercase letters")

    if not check_digit(pw):
        tips.append("Add at least one digit")

    if not check_symbol(pw):
        tips.append("Add at least one special symbol")

    return tips


def check_password_breach(pw):
    hashed = hashlib.sha1(pw.encode()).hexdigest().upper()

    prefix = hashed[:5]
    suffix = hashed[5:]

    url = f"https://api.pwnedpasswords.com/range/{prefix}"

    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()


    except requests.exceptions.Timeout:
        return None


    except requests.exceptions.ConnectionError:
        return None


    except requests.exceptions.HTTPError:
        return None


    except requests.exceptions.RequestException:
        return None

    for line in response.text.splitlines():
        hash_suffix, count = line.split(":")

        if hash_suffix == suffix:
            return int(count)

    return 0


def main():
    print("================================")
    print("       PASSGUARD v3.0")
    print("================================")
    print("Password Security Checker")
    print("Welcome!")

    common_passwords = load_common_passwords()

    password = getpass("\nEnter your password: ")
    breach_count = check_password_breach(password)

    score = calculate_score(password, common_passwords)
    entropy = calculate_entropy(password)

    is_common = is_common_password(password, common_passwords)
    has_common_word = contains_common_word(password, common_passwords)
    has_year = contains_year(password)
    has_keyboard_sequence = contains_keyboard_sequence(password)
    has_repeated_characters = contains_repeated_characters(password)

    if is_common:
        strength = "Weak"
    else:
        strength = get_strength(score)

    print("\n================================")
    print("       PASSWORD REPORT")
    print("================================")

    print("Score:", score, "/ 6")
    print("Strength:", strength)
    print("Estimated Entropy:", entropy, "bits")

    if breach_count is None:
        print("Breach Check: Unavailable")

    elif breach_count == 0:
        print("Breach Check: Not found")

    else:
        print("Breach Check: FOUND!")
        print("Times Seen:", breach_count)

    if is_common:
        print("WARNING: This is a common password!")

    if has_common_word:
        print("WARNING: Contains a common word!")

    if has_year:
        print("WARNING: Contains a year pattern!")

    if has_keyboard_sequence:
        print("WARNING: Contains a keyboard sequence!")

    if has_repeated_characters:
        print("WARNING: Contains repeated characters!")

    print("\nTips:")

    tips = get_tips(password)

    if tips:
        for tip in tips:
            print("-", tip)
    else:
        print("No improvements needed!")


if __name__ == "__main__":
    main()
