from logger import get_logger
import random
import time

logger = get_logger()

class BinanceFuturesClient:
    def __init__(self):
        pass

    def place_order(self, symbol, side, order_type, quantity, price=None):
        try:
            logger.info(f"Request: {symbol}, {side}, {order_type}, {quantity}, {price}")

            # simulate delay
            time.sleep(1)

            # fake response
            response = {
                "orderId": random.randint(10000, 99999),
                "symbol": symbol,
                "side": side,
                "type": order_type,
                "status": "FILLED" if order_type == "MARKET" else "NEW",
                "executedQty": quantity,
                "price": price if price else "market"
            }

            logger.info(f"Response: {response}")
            return response

        except Exception as e:
            logger.error(f"Error: {str(e)}")
            return {"error": str(e)}