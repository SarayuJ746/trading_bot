from binance.client import Client
import logging

TESTNET_URL = "https://testnet.binancefuture.com/fapi"

class BinanceClient:
    def __init__(self, api_key, api_secret):
        try:
            self.client = Client(api_key, api_secret)
            self.client.FUTURES_URL = TESTNET_URL
            logging.info("Binance Futures Testnet client initialized")
        except Exception as e:
            logging.error(f"Error initializing client: {e}")
            raise

    def place_order(self, **params):
        try:
            logging.info(f"Placing order: {params}")
            response = self.client.futures_create_order(**params)
            logging.info(f"Order response: {response}")
            return response
        except Exception as e:
            logging.error(f"API error: {e}")
            raise

    def get_balance(self):
        return self.client.futures_account_balance()