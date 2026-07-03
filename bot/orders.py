import logging
from binance.exceptions import BinanceAPIException, BinanceRequestException

logger = logging.getLogger('trading_bot.orders')

def place_futures_order(client, symbol, side, order_type, quantity, price=None):
    """Submits a futures order to the Binance API and handles exceptions."""
    logger.info(f"Preparing to place {order_type} {side} order for {quantity} {symbol}")

    params = {
        'symbol': symbol.upper(),
        'side': side.upper(),
        'type': order_type.upper(),
        'quantity': float(quantity)
    }

    if order_type.upper() == 'LIMIT':
        params['price'] = float(price)
        params['timeInForce'] = 'GTC' 

    try:
        logger.debug(f"API Request Parameters: {params}")
        response = client.futures_create_order(**params)
        
        logger.info(f"Order placed successfully. Order ID: {response.get('orderId')}")
        logger.debug(f"API Response JSON: {response}")
        return response

    except BinanceAPIException as e:
        logger.error(f"Binance API Exception: {e.status_code} - {e.message}")
        raise
    except BinanceRequestException as e:
        logger.error(f"Network/Connection Exception: {e}")
        raise
    except Exception as e:
        logger.error(f"Unexpected error occurred: {e}")
        raise