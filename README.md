# Binance Trading Bot (Testnet)

## Overview

This project implements a simple Python-based trading bot capable of placing orders on the Binance Testnet. The application provides a command-line interface (CLI) that allows users to place MARKET and LIMIT orders while logging API requests, responses, and errors.

The goal of this project is to demonstrate clean code structure, input validation, logging, and interaction with the Binance API.

---

## Features

- Place MARKET and LIMIT orders
- Support both BUY and SELL sides
- Command-line interface using argparse
- Input validation for order parameters
- Structured project architecture
- Logging of API requests, responses, and errors
- Error handling for invalid input and API failures

---

## Project Structure


trading_bot/
│
├── bot/
│ ├── init.py
│ ├── client.py
│ ├── orders.py
│ ├── validators.py
│ └── logging_config.py
│
├── cli.py
├── requirements.txt
├── trading_bot.log
└── README.md


---

## Requirements

- Python 3.x
- Binance API keys (Testnet)
- pip

---

## Installation

Clone the repository:


git clone <repository_url>
cd trading_bot


Create and activate a virtual environment:

Windows:


python -m venv venv
venv\Scripts\activate


Install dependencies:


pip install -r requirements.txt


---

## Environment Configuration

Create a `.env` file in the project root and add your Binance API credentials:


BINANCE_API_KEY=your_api_key
BINANCE_API_SECRET=your_api_secret


For security reasons, the `.env` file should not be committed to the repository.

---

## Usage

### Place a Market Order


python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.01


### Place a Limit Order


python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.01 --price 90000


---

## Example Output


===== ORDER REQUEST =====
Symbol: BTCUSDT
Side: SELL
Type: LIMIT
Quantity: 0.01
Price: 90000

===== ORDER RESPONSE =====
Order ID: 9517051
Status: NEW
Executed Qty: 0.00000000
Avg Price: None

Order placed successfully.


---

## Logging

All API requests, responses, and errors are recorded in the log file:


trading_bot.log


Example log entry:


2026-03-04 10:40:00 - INFO - Placing order: BTCUSDT SELL LIMIT 0.01 90000
2026-03-04 10:40:01 - INFO - Order response: {...}


---

## Assumptions

Due to regional access restrictions on the Binance Futures Testnet platform, the Futures test environment was not accessible from the current network.

As a result, the implementation uses the Binance Spot Testnet (https://testnet.binance.vision) for demonstrating order placement functionality.

The trading logic, CLI interface, validation, logging, and API interaction remain identical to what would be used with the Futures Testnet endpoints.

- The bot is designed for Binance Testnet usage.
- Spot Testnet keys were used due to regional restrictions on Futures Testnet access.
- LIMIT orders may remain in "NEW" status if the market price does not reach the specified limit price.

---

## Dependencies

Dependencies are listed in `requirements.txt`.

Example:


python-binance
python-dotenv


---

## Notes

This project is intended for demonstration and testing purposes only. It does not implement t
