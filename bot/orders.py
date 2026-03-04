import logging
from binance.exceptions import BinanceAPIException

def place_order(client, symbol, side, order_type, quantity, price=None):
    try:
        logging.info(f"Placing order: {symbol} {side} {order_type} {quantity} {price}")

        if order_type == "MARKET":
            order = client.futures_create_order(
                symbol=symbol,
                side=side,
                type=order_type,
                quantity=quantity,
            )
        else:
            order = client.create_order(
                symbol=symbol,
                side=side,
                type=order_type,
                quantity=quantity,
                price=str(price),
                timeInForce="GTC",
            )

        logging.info(f"Order response: {order}")
        return order

    except BinanceAPIException as e:
        logging.error(f"Binance API Error: {e}")
        raise
    except Exception as e:
        logging.error(f"Unexpected Error: {e}")
        raise