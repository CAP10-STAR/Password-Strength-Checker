import random
import re
import string


def check_password_strength(password: str) -> dict:
    rules = {
        "length": len(password) >= 8,
        "uppercase": bool(re.search(r"[A-Z]", password)),
        "lowercase": bool(re.search(r"[a-z]", password)),
        "number": bool(re.search(r"[0-9]", password)),
        "special": bool(re.search(r"[^A-Za-z0-9]", password)),
    }

    score = sum(rules.values())

    if len(password) == 0:
        strength = "Not entered"
    elif score <= 2:
        strength = "Weak"
    elif score <= 4:
        strength = "Medium"
    else:
        strength = "Strong"

    return {
        "score": score,
        "strength": strength,
        "rules": rules,
    }


def generate_strong_password(length: int = 12) -> str:
    length = max(8, length)
    chars = string.ascii_letters + string.digits + "!@#$%^&*()_+"
    return "".join(random.choice(chars) for _ in range(length))


def main() -> None:
    print("=== Password Strength Checker (ANUJPRATAP) ===")
    while True:
        print("\n1. Check password strength")
        print("2. Generate strong password")
        print("3. Exit")
        choice = input("Choose an option (1/2/3): ").strip()

        if choice == "1":
            password = input("Enter password to check: ")
            result = check_password_strength(password)
            print(f"Strength: {result['strength']} ({result['score']}/5)")
            print("Checklist:")
            print(f"  [{'OK' if result['rules']['length'] else 'NO'}] At least 8 characters")
            print(f"  [{'OK' if result['rules']['uppercase'] else 'NO'}] Uppercase letter (A-Z)")
            print(f"  [{'OK' if result['rules']['lowercase'] else 'NO'}] Lowercase letter (a-z)")
            print(f"  [{'OK' if result['rules']['number'] else 'NO'}] Number (0-9)")
            print(f"  [{'OK' if result['rules']['special'] else 'NO'}] Special character")
        elif choice == "2":
            new_password = generate_strong_password(12)
            result = check_password_strength(new_password)
            print(f"Generated Password: {new_password}")
            print(f"Strength: {result['strength']} ({result['score']}/5)")
        elif choice == "3":
            print("Exiting...")
            break
        else:
            print("Invalid choice. Please enter 1, 2, or 3.")


if __name__ == "__main__":
    main()
