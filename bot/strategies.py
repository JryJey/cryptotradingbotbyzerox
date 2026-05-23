"""Trading strategies"""

import logging
import pandas as pd
import numpy as np
from typing import Optional, List, Dict


class TradingStrategy:
    """Base class untuk trading strategies"""
    
    def __init__(self, name: str):
        """Initialize strategy
        
        Args:
            name: Strategy name
        """
        self.logger = logging.getLogger(__name__)
        self.name = name
    
    def analyze(self, ohlcv: List) -> Optional[str]:
        """Analyze market data dan return signal
        
        Args:
            ohlcv: OHLCV data
        
        Returns:
            'BUY', 'SELL', or None
        """
        raise NotImplementedError()


class SimpleMACrossover(TradingStrategy):
    """Simple Moving Average Crossover Strategy"""
    
    def __init__(self, fast_period: int = 10, slow_period: int = 20):
        """Initialize MA Crossover strategy
        
        Args:
            fast_period: Fast MA period
            slow_period: Slow MA period
        """
        super().__init__("SimpleMACrossover")
        self.fast_period = fast_period
        self.slow_period = slow_period
    
    def analyze(self, ohlcv: List) -> Optional[str]:
        """Analyze using MA crossover"""
        try:
            if len(ohlcv) < self.slow_period:
                return None
            
            # Convert to DataFrame
            df = pd.DataFrame(
                ohlcv,
                columns=['timestamp', 'open', 'high', 'low', 'close', 'volume']
            )
            
            # Calculate MAs
            df['ma_fast'] = df['close'].rolling(self.fast_period).mean()
            df['ma_slow'] = df['close'].rolling(self.slow_period).mean()
            
            # Get last two values
            current = df.iloc[-1]
            previous = df.iloc[-2]
            
            # Check crossover
            if (previous['ma_fast'] <= previous['ma_slow'] and 
                current['ma_fast'] > current['ma_slow']):
                return 'BUY'
            
            elif (previous['ma_fast'] >= previous['ma_slow'] and 
                  current['ma_fast'] < current['ma_slow']):
                return 'SELL'
            
            return None
        
        except Exception as e:
            self.logger.error(f"Error in analysis: {e}")
            return None


class RSIStrategy(TradingStrategy):
    """RSI based strategy"""
    
    def __init__(self, period: int = 14, overbought: float = 70, oversold: float = 30):
        """Initialize RSI strategy
        
        Args:
            period: RSI period
            overbought: Overbought level
            oversold: Oversold level
        """
        super().__init__("RSIStrategy")
        self.period = period
        self.overbought = overbought
        self.oversold = oversold
    
    def _calculate_rsi(self, prices: List[float]) -> float:
        """Calculate RSI"""
        if len(prices) < self.period:
            return 50
        
        deltas = np.diff(prices)
        seed = deltas[:self.period+1]
        up = seed[seed >= 0].sum() / self.period
        down = -seed[seed < 0].sum() / self.period
        rs = up / down if down != 0 else 0
        rsi = 100 - (100 / (1 + rs))
        
        return rsi
    
    def analyze(self, ohlcv: List) -> Optional[str]:
        """Analyze using RSI"""
        try:
            if len(ohlcv) < self.period + 1:
                return None
            
            # Extract close prices
            closes = [candle[4] for candle in ohlcv]
            
            # Calculate RSI
            rsi = self._calculate_rsi(closes)
            
            # Generate signals
            if rsi < self.oversold:
                return 'BUY'
            elif rsi > self.overbought:
                return 'SELL'
            
            return None
        
        except Exception as e:
            self.logger.error(f"Error in RSI analysis: {e}")
            return None
