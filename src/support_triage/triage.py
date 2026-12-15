# Coordinate the entire triage workflow

from support_triage.validator import validate_input
from support_triage.schemas import TriageOutput
from support_triage.prompts import SYSTEM_INSTRUCTIONS
from support_triage.llm_client import generate_response

def triage_message(customer_message: str) -> TriageOutput:
    """Validate, process and structure a customer support message."""

    validated_message = validate_input(customer_message)

    raw_response = generate_response(
        system_instruction=SYSTEM_INSTRUCTIONS,
        customer_message=validated_message,
        response_schema=TriageOutput.model_json_schema()
    )

    result = TriageOutput.model_validate_json(raw_response)

    return result