# CLI entry point
from support_triage.validator import validate_input


def main():
    user_msg = input("Enter customer message: ")

    try:
        message = validate_input(user_msg)
        print(f"\nValid message received:\n{message}")
    except (TypeError, ValueError) as exc:
        print(f"Invalid input: {exc}")

if __name__ == "__main__":
    main()