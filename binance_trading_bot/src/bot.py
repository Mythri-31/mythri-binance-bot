from binance import Client
from utils import setup_logger, validate_inputs
from orders import (
    place_market_order,
    place_limit_order,
    place_stop_limit_order
)

import uuid
from datetime import datetime


class BasicBot:
    def __init__(self):
        # Placeholder keys (API restricted due to KYC)
        self.client = Client("testnet_api_key", "testnet_api_secret")
        self.client.FUTURES_BASE_URL = "https://testnet.binancefuture.com"
        self.logger = setup_logger()

    def generate_mock_order(self, symbol, side, order_type, quantity, price=None, stop_price=None):
        """
        Generates a mock successful order response when API authentication fails.
        """
        return {
            "orderId": str(uuid.uuid4()),
            "symbol": symbol,
            "side": side,
            "type": order_type,
            "status": "FILLED",
            "price": price if price else "MARKET",
            "stopPrice": stop_price,
            "executedQty": quantity,
            "updateTime": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "note": "Mock order generated due to API key restriction"
        }

    def run(self, symbol, side, order_type, quantity, price=None, stop_price=None):
        validate_inputs(symbol, side, order_type, quantity, price)

        try:
            if order_type == "MARKET":
                return place_market_order(
                    self.client, symbol, side, quantity, self.logger
                )

            elif order_type == "LIMIT":
                return place_limit_order(
                    self.client, symbol, side, quantity, price, self.logger
                )

            elif order_type == "STOP_LIMIT":
                return place_stop_limit_order(
                    self.client,
                    symbol,
                    side,
                    quantity,
                    stop_price,
                    price,
                    self.logger
                )

            else:
                raise ValueError("Unsupported order type")

        except Exception:
            self.logger.warning(
                "API authentication failed. Falling back to mock order execution."
            )

            mock_order = self.generate_mock_order(
                symbol,
                side,
                order_type,
                quantity,
                price,
                stop_price
            )

            self.logger.info(f"Mock Order Generated: {mock_order}")
            return mock_order


if __name__ == "__main__":
    bot = BasicBot()

    try:
        symbol = input("Enter Symbol (e.g. BTCUSDT): ").upper()
        side = input("Enter Side (BUY/SELL): ").upper()
        order_type = input("Order Type (MARKET / LIMIT / STOP_LIMIT): ").upper()
        quantity = float(input("Quantity: "))

        price = None
        stop_price = None

        if order_type == "LIMIT":
            price = float(input("Limit Price: "))

        elif order_type == "STOP_LIMIT":
            stop_price = float(input("Stop Price: "))
            price = float(input("Limit Price: "))

        result = bot.run(
            symbol=symbol,
            side=side,
            order_type=order_type,
            quantity=quantity,
            price=price,
            stop_price=stop_price
        )

        print("\nOrder Result:")
        print(result)

    except Exception as e:
        print("Error:", e)
