# Crypto Trading Bot by ZeroX 🚀

Bot trading cryptocurrency otomatis dengan dashboard interaktif 3D untuk Binance & Bybit.

## 🎯 Fitur Utama

✅ **Trading Otomatis**
- Buy/Sell otomatis berdasarkan signal
- Stop Loss & Take Profit otomatis
- Multiple trading pairs support

✅ **Dashboard Interaktif 3D**
- Visualisasi data real-time immersive
- Chart analisis teknis
- Portfolio tracking
- Performance metrics

✅ **Notifikasi Real-time**
- Telegram notifications
- Email alerts
- Price alerts

✅ **Multi-Exchange Support**
- Binance
- Bybit
- Extensible untuk exchange lainnya

✅ **Database Lokal**
- SQLite untuk data persistence
- Trade history tracking
- Performance analytics

## 📋 Tech Stack

- **Backend**: Python 3.10+
- **API Clients**: CCXT, Python-Binance, Bybit-API
- **Dashboard**: Streamlit + Plotly (3D visualizations)
- **Database**: SQLite
- **Notifications**: Telegram Bot API
- **Data Analysis**: Pandas, NumPy
- **Technical Analysis**: TA-Lib, Pandas-TA

## 🚀 Quick Start

```bash
# Clone repository
git clone https://github.com/JryJey/cryptotradingbotbyzerox.git
cd cryptotradingbotbyzerox

# Setup virtual environment
python -m venv venv
source venv/bin/activate  # Linux/Mac
# atau
venv\\Scripts\\activate  # Windows

# Install dependencies
pip install -r requirements.txt

# Setup environment variables
cp .env.example .env
# Edit .env dengan API keys Anda

# Run dashboard
streamlit run app/dashboard.py

# Run bot (di terminal terpisah)
python bot/main.py
```

## 📁 Project Structure

```
crypotradingbotbyzerox/
├── bot/
│   ├── main.py              # Entry point bot
│   ├── trader.py            # Core trading logic
│   ├── strategies.py        # Trading strategies
│   └── exchanges/           # Exchange integrations
│       ├── binance_client.py
│       └── bybit_client.py
├── app/
│   ├── dashboard.py         # Streamlit dashboard
│   ├── components/          # UI components
│   └── utils/               # Dashboard utilities
├── data/
│   ├── database.py          # SQLite operations
│   └── models.py            # Data models
├── notifications/
│   ├── telegram.py          # Telegram alerts
│   └── email.py             # Email notifications
├── config/
│   ├── settings.py          # Configuration
│   └── strategies.json      # Strategy configs
├── logs/                    # Log files
├── requirements.txt         # Dependencies
├── .env.example            # Environment template
└── README.md               # This file
```

## ⚙️ Configuration

Salin `.env.example` ke `.env` dan isi:

```env
# Binance API
BINANCE_API_KEY=your_key_here
BINANCE_API_SECRET=your_secret_here

# Bybit API
BYBIT_API_KEY=your_key_here
BYBIT_API_SECRET=your_secret_here

# Telegram
TELEGRAM_TOKEN=your_bot_token
TELEGRAM_CHAT_ID=your_chat_id

# Trading Settings
TRADING_ENABLED=false
RISK_PERCENTAGE=2
STOP_LOSS_PERCENT=5
TAKE_PROFIT_PERCENT=10
```

## 🤖 Bot Commands

- `/start` - Mulai bot
- `/status` - Status trading saat ini
- `/portfolio` - Lihat portfolio
- `/stats` - Statistics
- `/stop` - Stop bot

## 📊 Dashboard Features

1. **Real-time Price Chart** - Candlestick chart 3D
2. **Portfolio Overview** - Total balance & PnL
3. **Active Orders** - Buy/Sell orders yang berjalan
4. **Trade History** - Riwayat semua trading
5. **Performance Metrics** - ROI, Win Rate, Sharpe Ratio
6. **Heatmap 3D** - Correlation & performance visualization

## ⚠️ Risk Warning

⚠️ **DISCLAIMER**: Bot ini adalah untuk educational purposes. Trading crypto memiliki risiko tinggi. Selalu:
- Test dengan amount kecil dulu
- Gunakan stop loss
- Monitor bot secara reguler
- Jangan pernah share API keys

## 🔐 Security

- Gunakan `.env` untuk sensitive data
- Jangan commit `.env` file
- Enable IP whitelist di exchange
- Gunakan API keys dengan restricted permissions
- Backup database Anda secara reguler

## 📝 License

MIT License - lihat LICENSE file

## 🤝 Support

Jika ada error atau pertanyaan, buat issue di repository ini.

---

**Dibuat dengan ❤️ oleh ZeroX Community**
