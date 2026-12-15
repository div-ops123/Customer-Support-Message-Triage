# CLI entry point
# Accept input and display results

from support_triage.triage import triage_message


def main():
    customer_message = input("Enter customer message: ")

    try:
        result = triage_message(customer_message)
        print("\nTriage Result:")
        print(result.model_dump_json(indent=2))

    except (TypeError, ValueError) as exc:
        print(f"\nUnable to process message: {exc}")

    print(result)

if __name__ == "__main__":
    main()