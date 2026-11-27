
import string
import math

from common_password import COMMON_PASSWORDS

def calculate_entropy(password):
    charset = 0

    if any(c.islower() for c in password):
        charset += 26

    if any(c.isupper() for c in password):
        charset += 26

    if any(c.isdigit() for c in password):
        charset += 10

    if any(c in string.punctuation for c in password):
        charset += len(string.punctuation)

    if charset == 0 or len(password) == 0:
        return 0

    entropy = len(password) * math.log2(charset)

    return entropy

def score_password(password):
    length = len(password)
    unique_characters = len(set(password))
    entropy = calculate_entropy(password)

    score = 0

    # Length check
    if length >= 8:
        score += 20

    if length >= 12:
        score += 15

    if length >= 16:
        score += 10

    # Complexity check
    if any(c.islower() for c in password):
        score += 10

    if any(c.isupper() for c in password):
        score += 10

    if any(c.isdigit() for c in password):
        score += 10

    if any(c in string.punctuation for c in password):
        score += 10

    # Unique character check
    if length > 0:
        unique_ratio = unique_characters / length

        if unique_ratio >= 0.5:
            score += 10

    # Entropy check
    if entropy >= 40:
        score += 5

    if entropy >= 60:
        score += 5

    # Common password check
    if password.lower() in COMMON_PASSWORDS:
        score = 0

    score = min(score, 100)

    if password.lower() in COMMON_PASSWORDS:
        verdict = "Very Weak"
    elif score < 40:
        verdict = "Weak"
    elif score < 70:
        verdict = "Moderate"
    else:
        verdict = "Strong"

    return {
        "length": length,
        "unique_characters": unique_characters,
        "entropy": entropy,
        "score": score,
        "verdict": verdict
    }