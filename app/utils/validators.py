def validate_order_id(order_id: str) -> int:
    if not order_id.isdigit():
        raise ValueError("Order ID must contain only digits.")

    value = int(order_id)

    if value <= 0:
        raise ValueError("Order ID must be greater than zero.")

    return value


def validate_phone(phone: str) -> str:
    normalized = phone.replace(" ", "").replace("-", "")

    if not normalized.startswith("+"):
        raise ValueError("Phone number must start with '+'.")

    if not normalized[1:].isdigit():
        raise ValueError("Phone number contains invalid characters.")

    return normalized
