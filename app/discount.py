def final_price(amount: int) -> int:
    """Return the discounted price in whole rubles, rounded down."""
    if amount <= 0:
        raise ValueError("Order amount must be positive")
    if amount >= 5000:
        return amount * 95 // 100
    return amount
