# Binance Futures Testnet Trading Bot

## Overview
This project is a Python CLI application that places MARKET and LIMIT orders on the Binance Futures Testnet (USDT-M).

The bot accepts user inputs from the command line and sends trading orders using the Binance API.  
It also includes input validation, logging, and error handling.

---

## Features
- Place **MARKET orders**
- Place **LIMIT orders**
- Supports **BUY and SELL**
- Command Line Interface using **argparse**
- **Input validation**
- **Logging** of API requests and responses
- **Error handling**

---

## Project Structure

```
trading_bot
│
├── bot
│   ├── __init__.py
│   ├── client.py
│   ├── orders.py
│   ├── validators.py
│   └── logging_config.py
│
├── cli.py
├── requirements.txt
├── README.md
└── trading_bot.log
```

---

## Setup Instructions

1. Clone the repository

```
git clone <your-github-repository-link>
```

2. Navigate to the project folder

```
cd trading_bot
```

3. Install required dependencies

```
pip install -r requirements.txt
```

4. Add your Binance Futures Testnet API keys in `cli.py`

Example:

```
API_KEY = "your_api_key"
API_SECRET = "your_secret_key"
```

---

## Run MARKET Order

Example command:

```
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.002
```

This places a **market order** that executes immediately at the current market price.

---

## Run LIMIT Order

Example command:

```
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.002 --price 70000
```

This places a **limit order** that will execute only when the market reaches the specified price.

---

## Logging

All API requests, responses, and errors are logged in:

```
trading_bot.log
```



## Assumptions

- User must have a **Binance Futures Testnet account**
- API keys must be generated from the **Binance Futures Testnet**
- Minimum order value must be **greater than 100 USDT**

---

## Technologies Used

- Python 3
- python-binance library
- argparse
- logging