# CLI entry point
from support_triage.validator import validate_input
from support_triage.schemas import TriageOutput


def main():
    user_msg = input("Enter customer message: ")

    response = {
            "category": "order_issue",
            "priority": "high",
            "summary": "Customer has not received their order.",
        }

    try:
        message = validate_input(user_msg)
        print(f"\nValid message received:\n{message}")
    except (TypeError, ValueError) as exc:
        print(f"Invalid input: {exc}")

    result = TriageOutput.model_validate(response)
    print(result)

if __name__ == "__main__":
    main()