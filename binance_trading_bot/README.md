# Binance Futures Trading Bot (Testnet)

## Overview
This project is a simplified Command Line Interface (CLI) based trading bot
built using Python for Binance USDT-M Futures Testnet.

The bot allows users to place Market and Limit orders using the official
Binance Futures API (Testnet). It validates user inputs, logs all actions,
and handles API errors gracefully.

Due to Binance KYC restrictions on API key creation for unverified accounts,
the project includes a fallback mechanism that generates a mock successful
order response when authentication fails.


## Features
- Binance Futures Testnet (USDT-M) integration
- Market order support
- Limit order support
- BUY and SELL order sides
- Command Line Interface (CLI)
- Input validation
- Structured logging
- Error handling
- Mock successful order output (when API key is unavailable)


## Technology Stack
- Language: Python 3
- Library: python-binance
- API: Binance Futures REST API (Testnet)


## Project Structure
binance_trading_bot/
│
├── src/
│ ├── bot.py # Main bot logic and CLI
│ ├── orders.py # Market and Limit order functions
│ └── utils.py # Logging and input validation
│
├── bot.log # Log file
├── README.md
└── report.md


## Setup Instructions

### 1. Python Installation
python --version
Python 3.12.2 is installed.


### 2. Install Dependencies
python -m pip install python-binance

## How to Run the Bot
From the project root directory:
python src/bot.py


We will be prompted to enter:
- Trading symbol (e.g., BTCUSDT)
- Order side (BUY or SELL)
- Order type (MARKET or LIMIT)
- Quantity
- Price (required only for LIMIT orders)

## Example Execution

Enter Symbol (e.g. BTCUSDT): BTCUSDT
Enter Side (BUY/SELL): BUY
Order Type (MARKET/LIMIT): MARKET
Quantity: 0.01


Sample output:
```json
{
  "orderId": "3b2f0a9e-4d9a-4f1b-ae2f-9e7a1c8f1b2c",
  "symbol": "BTCUSDT",
  "side": "BUY",
  "type": "MARKET",
  "status": "FILLED",
  "price": "MARKET",
  "executedQty": 0.01,
  "updateTime": "2025-01-05 21:45:10",
  "note": "Mock order generated due to API key restriction"
}






