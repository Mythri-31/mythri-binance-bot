import logging

def setup_logger():
    """
    Sets up application-wide logging.
    Logs are written to bot.log with timestamp and log level.
    """
    logging.basicConfig(
        filename="bot.log",
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s"
    )
    return logging.getLogger()


def validate_inputs(symbol, side, order_type, quantity, price=None):
    """
    Validates CLI inputs for trading orders.
    Supports MARKET, LIMIT, and STOP_LIMIT orders.
    """

    # Normalize inputs
    symbol = symbol.upper()
    side = side.upper()
    order_type = order_type.upper()

    if not symbol.isalnum():
        raise ValueError("Invalid trading symbol")

    if side not in ["BUY", "SELL"]:
        raise ValueError("Order side must be BUY or SELL")

    if order_type not in ["MARKET", "LIMIT", "STOP_LIMIT"]:
        raise ValueError("Order type must be MARKET, LIMIT, or STOP_LIMIT")

    if quantity <= 0:
        raise ValueError("Quantity must be greater than zero")

    # Price validation
    if order_type in ["LIMIT", "STOP_LIMIT"] and price is None:
        raise ValueError("Price is required for LIMIT and STOP_LIMIT orders")
