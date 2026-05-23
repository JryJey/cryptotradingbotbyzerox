"""Telegram notifications"""

import logging
import asyncio
from typing import Optional
from telegram import Bot
from telegram.error import TelegramError


class TelegramNotifier:
    """Telegram notification handler"""
    
    def __init__(self, token: str, chat_id: str):
        """Initialize Telegram notifier
        
        Args:
            token: Telegram bot token
            chat_id: Chat ID untuk send messages
        """
        self.logger = logging.getLogger(__name__)
        self.token = token
        self.chat_id = chat_id
        self.bot = Bot(token=token)
        self.logger.info("Telegram notifier initialized")
    
    async def send_message(self, message: str) -> bool:
        """Send message via Telegram
        
        Args:
            message: Message content
        
        Returns:
            True if successful, False otherwise
        """
        try:
            await self.bot.send_message(
                chat_id=self.chat_id,
                text=message,
                parse_mode='HTML'
            )
            self.logger.debug(f"Message sent: {message}")
            return True
        
        except TelegramError as e:
            self.logger.error(f"Telegram error: {e}")
            return False
        except Exception as e:
            self.logger.error(f"Error sending message: {e}")
            return False
    
    async def send_trade_alert(self, trade_info: dict) -> bool:
        """Send trade alert
        
        Args:
            trade_info: Trade information
        
        Returns:
            True if successful
        """
        message = f"""
<b>🔔 Trading Alert</b>

<b>Pair:</b> {trade_info.get('pair')}
<b>Side:</b> {trade_info.get('side')}
<b>Price:</b> ${trade_info.get('price')}
<b>Quantity:</b> {trade_info.get('quantity')}
<b>Status:</b> {trade_info.get('status')}
        """
        return await self.send_message(message)
    
    async def send_price_alert(self, pair: str, price: float, target: float) -> bool:
        """Send price alert
        
        Args:
            pair: Trading pair
            price: Current price
            target: Target price
        
        Returns:
            True if successful
        """
        message = f"""
<b>📊 Price Alert</b>

<b>Pair:</b> {pair}
<b>Current Price:</b> ${price}
<b>Target Price:</b> ${target}
        """
        return await self.send_message(message)
