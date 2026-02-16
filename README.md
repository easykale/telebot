# 🚀 Crypto Telegram Bot

A high-performance Telegram bot that provides real-time cryptocurrency prices, charts, and market data. Built with Python using a hybrid Object-Oriented and Functional architecture.

![Python](https://img.shields.io/badge/Python-3.10%2B-blue)
![License](https://img.shields.io/badge/License-MIT-green)
![Status](https://img.shields.io/badge/Status-Active-success)

## 🌟 Features

* **Real-time Prices:** Fetches live data from CoinGecko APIs.
* **Interactive Menus:** Uses Inline Keyboards for seamless navigation.
* **Charting:** Generates candle/line charts on demand. (Coming soon!)
* **Smart Caching:** Implements TTL caching to respect API rate limits.
* **Hybrid Architecture:**
    * **OOP:** Manages bot state, user sessions, and conversation handlers. (To Do)
    * **Functional:** Handles pure data transformation and API logic.

## 🛠️ Tech Stack

* **Language:** Python 3.10+
* **Framework:** `python-telegram-bot` (v20+ Async)
* **Data Source:** CoinGecko API (Free Tier)
* **HTTP Client:** `httpx` (Asynchronous)
* **Caching:** Custom Dictionary Implementation
* **Environment:** `python-dotenv` for security.


