
from password_checker import score_password
from password_suggestions import generate_password

def main():
    print("=== Password Strength Checker ===")

    password = input("Enter a password to check: ")

    result = score_password(password)

    print("\n--- Password Analysis ---")
    print("Length:", result["length"])
    print("Unique Characters:", result["unique_characters"])
    print("Entropy:", round(result["entropy"], 2), "bits")
    print("Score:", result["score"], "/ 100")
    print("Verdict:", result["verdict"])

    if result["verdict"] != "Strong":
        print("\nSuggested Strong Password:")
        print(generate_password())

if __name__ == "__main__":
    main()