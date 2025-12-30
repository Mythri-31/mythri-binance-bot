from binance import Client

def place_market_order(client, symbol, side, quantity, logger):
    try:
        order = client.futures_create_order(
            symbol=symbol,
            side=side,
            type="MARKET",
            quantity=quantity
        )
        logger.info(f"Market order placed successfully: {order}")
        return order

    except Exception as e:
        logger.error(f"Market order failed: {str(e)}")
        raise


def place_limit_order(client, symbol, side, quantity, price, logger):
    try:
        order = client.futures_create_order(
            symbol=symbol,
            side=side,
            type="LIMIT",
            timeInForce="GTC",
            quantity=quantity,
            price=price
        )
        logger.info(f"Limit order placed successfully: {order}")
        return order

    except Exception as e:
        logger.error(f"Limit order failed: {str(e)}")
        raise
def place_stop_limit_order(client, symbol, side, quantity, stop_price, limit_price, logger):
    try:
        order = client.futures_create_order(
            symbol=symbol,
            side=side,
            type="STOP",
            quantity=quantity,
            price=limit_price,
            stopPrice=stop_price,
            timeInForce="GTC"
        )
        logger.info(f"Stop-Limit order placed successfully: {order}")
        return order
    except Exception as e:
        logger.error(f"Stop-Limit order failed: {str(e)}")
        raise
