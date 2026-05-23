#!/usr/bin/env python3
"""
Main entry point untuk Crypto Trading Bot
"""

import os
import sys
import asyncio
import logging
from pathlib import Path
from dotenv import load_dotenv

# Add project root to path
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

from bot.trader import CryptoTrader
from bot.exchanges.binance_client import BinanceClient
from bot.exchanges.bybit_client import BybitClient
from data.database import Database
from notifications.telegram import TelegramNotifier

# Load environment variables
load_dotenv()

# Setup logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('logs/bot.log'),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)


class CryptoTradingBotApp:
    """Main application class untuk crypto trading bot"""

    def __init__(self):
        """Initialize bot application"""
        self.logger = logging.getLogger(__name__)
        self.db = Database()
        self.notifier = None
        self.trader = None
        self.exchanges = {}
        
        # Initialize exchanges
        self._init_exchanges()
        
        # Initialize notifier jika enabled
        if os.getenv('TELEGRAM_ENABLED', 'true').lower() == 'true':
            self._init_telegram()
    
    def _init_exchanges(self):
        """Initialize exchange clients"""
        try:
            # Binance
            if os.getenv('BINANCE_API_KEY'):
                self.exchanges['binance'] = BinanceClient(
                    api_key=os.getenv('BINANCE_API_KEY'),
                    api_secret=os.getenv('BINANCE_API_SECRET'),
                    testnet=os.getenv('BINANCE_TESTNET', 'false').lower() == 'true'
                )
                self.logger.info("✅ Binance client initialized")
            
            # Bybit
            if os.getenv('BYBIT_API_KEY'):
                self.exchanges['bybit'] = BybitClient(
                    api_key=os.getenv('BYBIT_API_KEY'),
                    api_secret=os.getenv('BYBIT_API_SECRET'),
                    testnet=os.getenv('BYBIT_TESTNET', 'true').lower() == 'true'
                )
                self.logger.info("✅ Bybit client initialized")
        
        except Exception as e:
            self.logger.error(f"❌ Error initializing exchanges: {e}")
            raise
    
    def _init_telegram(self):
        """Initialize Telegram notifier"""
        try:
            self.notifier = TelegramNotifier(
                token=os.getenv('TELEGRAM_BOT_TOKEN'),
                chat_id=os.getenv('TELEGRAM_CHAT_ID')
            )
            self.logger.info("✅ Telegram notifier initialized")
        except Exception as e:
            self.logger.warning(f"⚠️ Telegram initialization failed: {e}")
    
    def _init_trader(self):
        """Initialize trader with primary exchange"""
        primary = os.getenv('PRIMARY_EXCHANGE', 'binance')
        if primary not in self.exchanges:
            raise ValueError(f"Primary exchange '{primary}' not initialized")
        
        self.trader = CryptoTrader(
            exchange_client=self.exchanges[primary],
            database=self.db,
            notifier=self.notifier
        )
        self.logger.info(f"✅ Trader initialized with {primary}")
    
    async def start(self):
        """Start bot"""
        try:
            self.logger.info("="*50)
            self.logger.info("🚀 Starting Crypto Trading Bot...")
            self.logger.info("="*50)
            
            self._init_trader()
            
            # Send startup notification
            if self.notifier:
                await self.notifier.send_message("🚀 Bot started successfully!")
            
            # Run trader
            await self.trader.run()
        
        except KeyboardInterrupt:
            self.logger.info("\n⏹️ Bot stopped by user")
            await self.stop()
        except Exception as e:
            self.logger.error(f"❌ Fatal error: {e}", exc_info=True)
            if self.notifier:
                await self.notifier.send_message(f"❌ Bot error: {str(e)}")
            raise
    
    async def stop(self):
        """Stop bot gracefully"""
        self.logger.info("Shutting down...")
        
        if self.trader:
            await self.trader.stop()
        
        # Close database
        self.db.close()
        
        # Send shutdown notification
        if self.notifier:
            await self.notifier.send_message("⏹️ Bot stopped")
        
        self.logger.info("👋 Goodbye!")


async def main():
    """Main entry point"""
    # Create logs directory if not exists
    Path('logs').mkdir(exist_ok=True)
    Path('data').mkdir(exist_ok=True)
    
    app = CryptoTradingBotApp()
    await app.start()


if __name__ == '__main__':
    # Run async main
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("\n👋 Exiting...")
    except Exception as e:
        print(f"❌ Error: {e}")
        sys.exit(1)
