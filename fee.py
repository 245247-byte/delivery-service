from enum import IntEnum

class DeliveryRate(IntEnum):
    STANDARD = 100
    PRIORITY = 150
    EXPRESS = 200

def calculate_fee(kind: str, quantity: int) -> int:
    if quantity < 1:
        raise ValueError("Quantity must be at least 1")

    try:
        rate = DeliveryRate[kind.strip().upper()]
    except KeyError:
        raise ValueError(f"Unknown delivery type: {kind!r}") from None

    return quantity * rate

if __name__ == "__main__":
    print(calculate_fee("express", 3))  
