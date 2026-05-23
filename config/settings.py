"""Configuration settings"""

import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# ===========================
# EXCHANGE CONFIGURATION
# ===========================
PRIMARY_EXCHANGE = os.getenv('PRIMARY_EXCHANGE', 'binance')
SECONDARY_EXCHANGE = os.getenv('SECONDARY_EXCHANGE', 'bybit')

# Binance
BINANCE_API_KEY = os.getenv('BINANCE_API_KEY')
BINANCE_API_SECRET = os.getenv('BINANCE_API_SECRET')
BINANCE_TESTNET = os.getenv('BINANCE_TESTNET', 'false').lower() == 'true'

# Bybit
BYBIT_API_KEY = os.getenv('BYBIT_API_KEY')
BYBIT_API_SECRET = os.getenv('BYBIT_API_SECRET')
BYBIT_TESTNET = os.getenv('BYBIT_TESTNET', 'true').lower() == 'true'

# ===========================
# TRADING CONFIGURATION
# ===========================
TRADING_ENABLED = os.getenv('TRADING_ENABLED', 'false').lower() == 'true'
DRY_RUN = os.getenv('DRY_RUN', 'true').lower() == 'true'
RISK_PERCENTAGE = float(os.getenv('RISK_PERCENTAGE', '2'))
MAX_POSITION_SIZE = float(os.getenv('MAX_POSITION_SIZE', '1000'))
STOP_LOSS_PERCENT = float(os.getenv('STOP_LOSS_PERCENT', '5'))
TAKE_PROFIT_PERCENT = float(os.getenv('TAKE_PROFIT_PERCENT', '10'))

# Trading pairs
TRADING_PAIRS = os.getenv('TRADING_PAIRS', 'BTC/USDT,ETH/USDT').split(',')

# ===========================
# TELEGRAM CONFIGURATION
# ===========================
TELEGRAM_ENABLED = os.getenv('TELEGRAM_ENABLED', 'true').lower() == 'true'
TELEGRAM_BOT_TOKEN = os.getenv('TELEGRAM_BOT_TOKEN')
TELEGRAM_CHAT_ID = os.getenv('TELEGRAM_CHAT_ID')

# ===========================
# DATABASE CONFIGURATION
# ===========================
DB_PATH = os.getenv('DB_PATH', 'data/trading_bot.db')
DB_BACKUP_ENABLED = os.getenv('DB_BACKUP_ENABLED', 'true').lower() == 'true'
DB_BACKUP_INTERVAL = int(os.getenv('DB_BACKUP_INTERVAL', '3600'))

# ===========================
# LOGGING CONFIGURATION
# ===========================
LOG_LEVEL = os.getenv('LOG_LEVEL', 'INFO')
LOG_FILE = os.getenv('LOG_FILE', 'logs/bot.log')
LOG_MAX_SIZE = int(os.getenv('LOG_MAX_SIZE', '10485760'))
LOG_BACKUP_COUNT = int(os.getenv('LOG_BACKUP_COUNT', '5'))

# ===========================
# API CONFIGURATION
# ===========================
API_TIMEOUT = int(os.getenv('API_TIMEOUT', '30'))
API_RETRY_ATTEMPTS = int(os.getenv('API_RETRY_ATTEMPTS', '3'))
API_RETRY_DELAY = int(os.getenv('API_RETRY_DELAY', '1'))
