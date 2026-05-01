# Binance Futures Trading Bot (Simulated)

## Overview
This is a CLI-based trading bot built in Python that simulates placing orders on Binance Futures.

## Features
- Supports BUY and SELL orders
- Supports MARKET and LIMIT order types
- Command-line interface using argparse
- Structured code (client + CLI separation)
- Logging of requests and responses
- Error handling

## Setup
Install dependencies:
pip install -r requirements.txt

## Usage

### MARKET Order
python main.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001

### LIMIT Order
python main.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 40000

## Logs
All API requests and responses are logged in:
logs/bot.log

## Note
This project uses a simulated trading environment (mock responses) for demonstration purposes.
The client layer can be easily extended to integrate with the real Binance Futures Testnet API.