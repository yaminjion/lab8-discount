def final_price(amount: int) -> int:
    """Рассчитать сумму со скидкой и округлить вниз до целого рубля."""
    if amount <= 0:
        raise ValueError("Сумма заказа должна быть положительной")
    if amount >= 5000:
        return amount * 95 // 100
    return amount
