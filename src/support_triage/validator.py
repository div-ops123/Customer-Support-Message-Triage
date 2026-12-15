# Validate user input

def validate_input(user_msg: str):
    """Validate and normalize a customer support message."""
    if not isinstance(user_msg, str):
        raise TypeError("Customer message must be a string.")
    
    user_msg = user_msg.strip()

    if not user_msg:
        raise ValueError("Customer message cannot be empty")
    
    return user_msg

