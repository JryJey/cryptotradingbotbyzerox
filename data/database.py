"""Database operations"""

import sqlite3
import logging
from pathlib import Path
from datetime import datetime
from typing import List, Dict, Optional


class Database:
    """SQLite database manager"""
    
    def __init__(self, db_path: str = 'data/trading_bot.db'):
        """Initialize database
        
        Args:
            db_path: Path to SQLite database file
        """
        self.logger = logging.getLogger(__name__)
        self.db_path = db_path
        
        # Create data directory if not exists
        Path(db_path).parent.mkdir(parents=True, exist_ok=True)
        
        # Initialize tables
        self._init_tables()
        self.logger.info(f"Database initialized at {db_path}")
    
    def _get_connection(self) -> sqlite3.Connection:
        """Get database connection"""
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        return conn
    
    def _init_tables(self):
        """Create tables if not exist"""
        conn = self._get_connection()
        cursor = conn.cursor()
        
        # Trades table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS trades (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                timestamp TEXT NOT NULL,
                exchange TEXT NOT NULL,
                pair TEXT NOT NULL,
                side TEXT NOT NULL,
                order_type TEXT NOT NULL,
                quantity REAL NOT NULL,
                price REAL NOT NULL,
                commission REAL DEFAULT 0,
                status TEXT DEFAULT 'OPEN',
                close_time TEXT,
                close_price REAL,
                profit_loss REAL,
                roi REAL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        # Orders table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS orders (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                exchange_order_id TEXT UNIQUE NOT NULL,
                exchange TEXT NOT NULL,
                pair TEXT NOT NULL,
                side TEXT NOT NULL,
                order_type TEXT NOT NULL,
                quantity REAL NOT NULL,
                price REAL,
                status TEXT NOT NULL,
                filled_quantity REAL DEFAULT 0,
                avg_price REAL,
                commission REAL DEFAULT 0,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        # Balance history table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS balance_history (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                timestamp TEXT NOT NULL,
                asset TEXT NOT NULL,
                balance REAL NOT NULL,
                usd_value REAL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        # Signals table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS signals (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                timestamp TEXT NOT NULL,
                pair TEXT NOT NULL,
                strategy TEXT NOT NULL,
                signal TEXT NOT NULL,
                price REAL NOT NULL,
                confidence REAL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        conn.commit()
        conn.close()
    
    def add_trade(self, trade_data: Dict) -> int:
        """Add new trade record
        
        Args:
            trade_data: Trade data dictionary
        
        Returns:
            Trade ID
        """
        try:
            conn = self._get_connection()
            cursor = conn.cursor()
            
            cursor.execute('''
                INSERT INTO trades (
                    timestamp, exchange, pair, side, order_type,
                    quantity, price, commission, status
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
            ''', (
                trade_data.get('timestamp', datetime.now().isoformat()),
                trade_data['exchange'],
                trade_data['pair'],
                trade_data['side'],
                trade_data['order_type'],
                trade_data['quantity'],
                trade_data['price'],
                trade_data.get('commission', 0),
                trade_data.get('status', 'OPEN')
            ))
            
            conn.commit()
            trade_id = cursor.lastrowid
            conn.close()
            
            self.logger.info(f"Trade added: {trade_id}")
            return trade_id
        
        except Exception as e:
            self.logger.error(f"Error adding trade: {e}")
            raise
    
    def get_trades(self, limit: int = 100) -> List[Dict]:
        """Get recent trades
        
        Args:
            limit: Maximum number of trades to fetch
        
        Returns:
            List of trade records
        """
        try:
            conn = self._get_connection()
            cursor = conn.cursor()
            
            cursor.execute('''
                SELECT * FROM trades
                ORDER BY created_at DESC
                LIMIT ?
            ''', (limit,))
            
            trades = [dict(row) for row in cursor.fetchall()]
            conn.close()
            
            return trades
        
        except Exception as e:
            self.logger.error(f"Error fetching trades: {e}")
            return []
    
    def add_signal(self, signal_data: Dict) -> int:
        """Add trading signal
        
        Args:
            signal_data: Signal data
        
        Returns:
            Signal ID
        """
        try:
            conn = self._get_connection()
            cursor = conn.cursor()
            
            cursor.execute('''
                INSERT INTO signals (
                    timestamp, pair, strategy, signal, price, confidence
                ) VALUES (?, ?, ?, ?, ?, ?)
            ''', (
                signal_data.get('timestamp', datetime.now().isoformat()),
                signal_data['pair'],
                signal_data['strategy'],
                signal_data['signal'],
                signal_data['price'],
                signal_data.get('confidence')
            ))
            
            conn.commit()
            signal_id = cursor.lastrowid
            conn.close()
            
            return signal_id
        
        except Exception as e:
            self.logger.error(f"Error adding signal: {e}")
            raise
    
    def close(self):
        """Close database connections"""
        # SQLite handles this automatically
        self.logger.info("Database closed")
