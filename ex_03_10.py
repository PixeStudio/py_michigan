def has_min_length(pw: str, length: int = 8) -> bool:
    return len(pw) >= length

def has_letter(pw: str) -> bool:
    return any(ch.isalpha() for ch in pw)

def has_digit(pw: str) -> bool:
    return any(ch.isdigit() for ch in pw)

def has_special(pw: str, specials="!@#$%") -> bool:
    return any(ch in specials for ch in pw)

def has_upper(pw: str) -> bool:
    return any(ch.isupper() for ch in pw)

def analyze_password(pw: str) -> dict[str, bool]:
    return {
        "length_ok": has_min_length(pw),
        "letter_ok": has_letter(pw),
        "digit_ok": has_digit(pw),
        "upper_ok": has_upper(pw),
        "special_ok": has_special(pw)
    }

def main():
    try:
        pw = input("Enter password: ").strip()
        if not pw:
            raise ValueError("Password cannot be empty!")
        results = analyze_password(pw)
        print(results)
        if all(results.values()):
            print("Strong password")
        else:
            print("Weak password")
    except ValueError as e:
        print("Error: ", e)

if __name__ == "__main__":
    main()