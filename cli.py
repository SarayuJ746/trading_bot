import argparse
import logging

from bot.client import BinanceClient
from bot.orders import place_market_order, place_limit_order
from bot.validators import validate_side, validate_order_type
from bot.logging_config import setup_logger

API_KEY = "C7lGZrBObIfvhLS84IGaKhvxYaUfilnsPaqPoEYKiKPylM2kP279AjY3XrH85roh"
API_SECRET = "4yCSOv2euQ2lTaMFMvGgMa1VAh0Y2x6oky8ge8y3fzeXxn74BYKPQe65d5ezsP3J"

def main():

    setup_logger()

    parser = argparse.ArgumentParser()

    parser.add_argument("--symbol", required=True)
    parser.add_argument("--side", required=True)
    parser.add_argument("--type", required=True)
    parser.add_argument("--quantity", required=True, type=float)
    parser.add_argument("--price", type=float)

    args = parser.parse_args()

    side = validate_side(args.side)
    order_type = validate_order_type(args.type)

    client = BinanceClient(API_KEY, API_SECRET)

    print("Order Request")
    print(args)

    try:

        if order_type == "MARKET":

            response = place_market_order(
                client,
                args.symbol,
                side,
                args.quantity
            )

        else:

            if args.price is None:
                raise ValueError("Price required for LIMIT order")

            response = place_limit_order(
                client,
                args.symbol,
                side,
                args.quantity,
                args.price
            )

        print("Order Response:")
        print(response)

    except Exception as e:

        logging.error(str(e))
        print("Order Failed:", e)


if __name__ == "__main__":
    main()