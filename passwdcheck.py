import re
import math
from tqdm import tqdm

def is_common_passwd(passwd, filename="rockyou.txt"):
    try:
        with open(filename, "r", encoding="latin-1", errors="ignore") as f:
            total_lines = sum(1 for _ in f)

        with open(filename, "r", encoding="latin-1", errors="ignore") as f:
            for line in tqdm(f, total=total_lines, desc="Checking common password", ncols=80):
                if passwd == line.strip():
                    return True
    except FileNotFoundError:
        print("ERROR: File not found!")
        return False
    
    return False

def convert_time(seconds):
    units = [
        ("centuries", 3155760000),
        ("years", 31557600),
        ("days", 86400),
        ("hours", 3600),
        ("minutes", 60),
        ("seconds", 1),
    ]

    for unit, divider in units:
        if seconds >= divider:
            value = seconds / divider
            return f"{value:.2f} {unit}"

    return f"{seconds:.2f} seconds"

def estimate_bruteforce_time(password, attempts_per_second=1_000_000_000):
    length = len(password)

    # Hitung charset
    charset = 0
    if re.search(r"[a-z]", password): charset += 26
    if re.search(r"[A-Z]", password): charset += 26
    if re.search(r"[0-9]", password): charset += 10
    if re.search(r"[\W_]", password): charset += 33

    if charset == 0:
        return "Invalid password"

    total_combinations = charset ** length
    seconds = total_combinations / attempts_per_second

    # RETURN HARUS DI SINI
    return convert_time(seconds)

def check_passwd_strength(passwd):
    score = 0

    if len(passwd) >= 8: score += 1
    if re.search(r"[a-z]", passwd): score += 1
    if re.search(r"[A-Z]", passwd): score += 1
    if re.search(r"[0-9]", passwd): score += 1
    if re.search(r"[\W_]", passwd): score += 1
    if len(passwd) >= 12: score += 2

    if score <= 1:
        strength = "So Bad"
    elif score <= 3:
        strength = "Weak"
    elif score == 5:
        strength = "Ok"
    else:
        strength = "Good"

    return score, strength


if __name__ == "__main__":
    pwd = input("Enter your password: ")

    print("\n[1] Checking common password...")
    if is_common_passwd(pwd):
        print("\nThis password are common password!")
        print("Strength: Very very weak!")
    else:
        print("\n You can use this password")

    score, desc = check_passwd_strength(pwd)
    print(f"\nScore: {score}")
    print(f"Strength: {desc}")

    print("\n[2] Estimating bruteforce time...")
    time_est = estimate_bruteforce_time(pwd)
    print(f"Estimated bruteforce time: {time_est}")