"""Data models"""

from dataclasses import dataclass
from datetime import datetime
from typing import Optional


@dataclass
class Trade:
    """Trade model"""
    id: Optional[int]
    timestamp: datetime
    exchange: str
    pair: str
    side: str  # BUY or SELL
    order_type: str  # MARKET or LIMIT
    quantity: float
    price: float
    commission: float = 0
    status: str = 'OPEN'  # OPEN, CLOSED, CANCELLED
    close_time: Optional[datetime] = None
    close_price: Optional[float] = None
    profit_loss: Optional[float] = None
    roi: Optional[float] = None


@dataclass
class Order:
    """Order model"""
    id: Optional[int]
    exchange_order_id: str
    exchange: str
    pair: str
    side: str
    order_type: str
    quantity: float
    price: Optional[float]
    status: str
    filled_quantity: float = 0
    avg_price: Optional[float] = None
    commission: float = 0


@dataclass
class Signal:
    """Trading signal model"""
    id: Optional[int]
    timestamp: datetime
    pair: str
    strategy: str
    signal: str  # BUY, SELL, HOLD
    price: float
    confidence: Optional[float] = None
