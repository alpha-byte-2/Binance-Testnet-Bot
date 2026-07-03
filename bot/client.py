import os
import logging
from binance.client import Client
from dotenv import load_dotenv

logger = logging.getLogger('trading_bot.client')

def get_binance_client():
    """Loads environment variables and initializes the Binance client in Testnet mode."""
    load_dotenv()
    
    api_key = os.getenv('BINANCE_API_KEY')
    api_secret = os.getenv('BINANCE_API_SECRET')

    if not api_key or not api_secret:
        logger.error("API credentials not found in environment variables.")
        raise ValueError("Missing API credentials. Please set BINANCE_API_KEY and BINANCE_API_SECRET in the .env file.")


    client = Client(api_key, api_secret, testnet=True)
    return client