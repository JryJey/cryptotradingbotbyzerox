"""Binance exchange client"""

import asyncio
import logging
from binance.client import Client as BinanceClient_
from binance.exceptions import BinanceAPIException
from typing import List, Dict, Optional


class BinanceClient:
    """Binance exchange client wrapper"""
    
    def __init__(self, api_key: str, api_secret: str, testnet: bool = False):
        """Initialize Binance client
        
        Args:
            api_key: Binance API key
            api_secret: Binance API secret
            testnet: Use testnet jika True
        """
        self.logger = logging.getLogger(__name__)
        self.api_key = api_key
        self.api_secret = api_secret
        self.testnet = testnet
        
        # Initialize client
        if testnet:
            self.client = BinanceClient_(
                api_key=api_key,
                api_secret=api_secret,
                testnet=True
            )
        else:
            self.client = BinanceClient_(
                api_key=api_key,
                api_secret=api_secret
            )
        
        self.logger.info(f"Binance client initialized (testnet={testnet})")
    
    async def get_balance(self) -> Dict[str, float]:
        """Get account balance
        
        Returns:
            Dict dengan asset dan available amount
        """
        try:
            loop = asyncio.get_event_loop()
            account = await loop.run_in_executor(
                None,
                self.client.get_account
            )
            
            balance = {}
            for asset in account['balances']:
                if float(asset['free']) > 0:
                    balance[asset['asset']] = float(asset['free'])
            
            return balance
        except BinanceAPIException as e:
            self.logger.error(f"Binance API error: {e}")
            raise
    
    async def get_trading_pairs(self) -> List[str]:
        """Get list of supported trading pairs
        
        Returns:
            List of trading pairs (e.g., ['BTC/USDT', 'ETH/USDT'])
        """
        try:
            loop = asyncio.get_event_loop()
            exchange_info = await loop.run_in_executor(
                None,
                self.client.get_exchange_info
            )
            
            pairs = []
            for symbol in exchange_info['symbols']:
                if symbol['status'] == 'TRADING':
                    # Convert BTCUSDT to BTC/USDT
                    base = symbol['baseAsset']
                    quote = symbol['quoteAsset']
                    pairs.append(f"{base}/{quote}")
            
            return pairs
        except Exception as e:
            self.logger.error(f"Error getting trading pairs: {e}")
            return []
    
    async def get_ohlcv(self, pair: str, timeframe: str) -> List:
        """Get OHLCV data
        
        Args:
            pair: Trading pair (e.g., 'BTC/USDT')
            timeframe: Timeframe (e.g., '1h', '1d')
        
        Returns:
            List of [timestamp, open, high, low, close, volume]
        """
        try:
            # Convert pair format: BTC/USDT -> BTCUSDT
            symbol = pair.replace('/', '')
            
            loop = asyncio.get_event_loop()
            klines = await loop.run_in_executor(
                None,
                lambda: self.client.get_klines(
                    symbol=symbol,
                    interval=timeframe,
                    limit=100
                )
            )
            
            ohlcv = []
            for kline in klines:
                ohlcv.append([
                    int(kline[0]),      # timestamp
                    float(kline[1]),    # open
                    float(kline[2]),    # high
                    float(kline[3]),    # low
                    float(kline[4]),    # close
                    float(kline[7])     # volume
                ])
            
            return ohlcv
        except Exception as e:
            self.logger.error(f"Error getting OHLCV for {pair}: {e}")
            return []
    
    async def get_open_orders(self) -> List[Dict]:
        """Get all open orders
        
        Returns:
            List of open orders
        """
        try:
            loop = asyncio.get_event_loop()
            orders = await loop.run_in_executor(
                None,
                self.client.get_open_orders
            )
            return orders
        except Exception as e:
            self.logger.error(f"Error getting open orders: {e}")
            return []
    
    async def place_order(
        self,
        pair: str,
        side: str,
        order_type: str,
        quantity: float,
        price: Optional[float] = None
    ) -> Dict:
        """Place order
        
        Args:
            pair: Trading pair
            side: 'BUY' or 'SELL'
            order_type: 'MARKET' or 'LIMIT'
            quantity: Order quantity
            price: Price untuk LIMIT orders
        
        Returns:
            Order response
        """
        try:
            symbol = pair.replace('/', '')
            
            loop = asyncio.get_event_loop()
            
            if order_type == 'MARKET':
                order = await loop.run_in_executor(
                    None,
                    lambda: self.client.order_market(
                        symbol=symbol,
                        side=side,
                        quantity=quantity
                    )
                )
            else:  # LIMIT
                order = await loop.run_in_executor(
                    None,
                    lambda: self.client.order_limit(
                        symbol=symbol,
                        side=side,
                        quantity=quantity,
                        price=price
                    )
                )
            
            self.logger.info(f"Order placed: {order}")
            return order
        
        except Exception as e:
            self.logger.error(f"Error placing order: {e}")
            raise
