"""
Database management for Autonomous Cashflow Agent
"""
import sqlite3
import os
import sys
from datetime import datetime
from typing import Optional, Dict, Any, List

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from config import DATABASE_PATH, TreasuryConfig

def get_connection():
    os.makedirs(os.path.dirname(DATABASE_PATH), exist_ok=True)
    conn = sqlite3.connect(DATABASE_PATH, timeout=30.0)
    conn.execute("PRAGMA journal_mode=WAL;")
    conn.execute("PRAGMA busy_timeout = 30000;")
    conn.row_factory = sqlite3.Row
    return conn

def init_db(initial_capital: float = TreasuryConfig.INITIAL_CAPITAL):
    conn = get_connection()
    cursor = conn.cursor()

    # Bảng Ngân Khố (Treasury)
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS treasury (
        id INTEGER PRIMARY KEY CHECK (id = 1),
        cash_balance REAL NOT NULL,
        owner_payout_pool REAL NOT NULL DEFAULT 0.0,
        hardware_pool REAL NOT NULL DEFAULT 0.0,
        total_revenue REAL NOT NULL DEFAULT 0.0,
        total_api_cost REAL NOT NULL DEFAULT 0.0,
        total_dividends_paid REAL NOT NULL DEFAULT 0.0,
        updated_at TEXT NOT NULL
    );
    """)

    # Bảng Các Thử Nghiệm Kinh Doanh (Experiments)
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS experiments (
        id TEXT PRIMARY KEY,
        title TEXT NOT NULL,
        niche TEXT NOT NULL,
        deliverable_type TEXT NOT NULL,
        status TEXT NOT NULL,
        allocated_budget REAL NOT NULL,
        spent_budget REAL NOT NULL DEFAULT 0.0,
        revenue_generated REAL NOT NULL DEFAULT 0.0,
        net_profit REAL NOT NULL DEFAULT 0.0,
        metadata_json TEXT,
        article_url TEXT,
        created_at TEXT NOT NULL,
        updated_at TEXT NOT NULL
    );
    """)

    # Nâng cấp bảng nếu thiếu cột article_url
    cursor.execute("PRAGMA table_info(experiments)")
    cols = [r[1] for r in cursor.fetchall()]
    if "article_url" not in cols:
        cursor.execute("ALTER TABLE experiments ADD COLUMN article_url TEXT")

    # Bảng Sổ Cái Giao Dịch (Ledger / Transactions)
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS transactions (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        experiment_id TEXT,
        tx_type TEXT NOT NULL,
        amount REAL NOT NULL,
        description TEXT NOT NULL,
        timestamp TEXT NOT NULL,
        FOREIGN KEY (experiment_id) REFERENCES experiments (id)
    );
    """)

    # Bảng Video Tự Động (AI Videos cho TikTok, YouTube Shorts, Reels)
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS videos (
        id TEXT PRIMARY KEY,
        title TEXT NOT NULL,
        topic TEXT NOT NULL,
        script_text TEXT NOT NULL,
        video_path TEXT NOT NULL,
        duration REAL DEFAULT 0.0,
        hashtags TEXT,
        youtube_copy TEXT,
        tiktok_copy TEXT,
        reels_copy TEXT,
        web_url TEXT,
        language TEXT DEFAULT 'vi',
        created_at TEXT NOT NULL
    );
    """)

    try:
        cursor.execute("ALTER TABLE videos ADD COLUMN language TEXT DEFAULT 'vi'")
    except Exception:
        pass

    # Bảng Cấu Hình Hệ Thống (Settings: Webhook, Kênh YouTube, TikTok)
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS system_settings (
        key TEXT PRIMARY KEY,
        value TEXT NOT NULL,
        updated_at TEXT NOT NULL
    );
    """)

    # Bảng Vị Thế Đầu Tư & Quant Scalp (Chứng Khoán VN, Mỹ & Crypto)
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS active_positions (
        id TEXT PRIMARY KEY,
        symbol TEXT NOT NULL,
        asset_type TEXT DEFAULT 'STOCK',
        entry_price REAL NOT NULL,
        invested_amount REAL NOT NULL,
        stop_loss REAL NOT NULL,
        take_profit REAL NOT NULL,
        is_real INTEGER DEFAULT 0,
        status TEXT NOT NULL DEFAULT 'OPEN',
        close_price REAL DEFAULT 0.0,
        profit_loss REAL DEFAULT 0.0,
        close_reason TEXT,
        created_at TEXT NOT NULL,
        updated_at TEXT NOT NULL
    );
    """)

    # Khởi tạo ngân khố nếu chưa có
    cursor.execute("SELECT id FROM treasury WHERE id = 1")
    row = cursor.fetchone()
    if not row:
        now = datetime.utcnow().isoformat()
        cursor.execute("""
            INSERT INTO treasury (id, cash_balance, owner_payout_pool, hardware_pool, total_revenue, total_api_cost, total_dividends_paid, updated_at)
            VALUES (1, ?, 0.0, 0.0, 0.0, 0.0, 0.0, ?)
        """, (initial_capital, now))
        
        cursor.execute("""
            INSERT INTO transactions (experiment_id, tx_type, amount, description, timestamp)
            VALUES (NULL, 'CAPITAL_DEPOSIT', ?, 'Cấp vốn mồi ban đầu từ Chủ', ?)
        """, (initial_capital, now))

    conn.commit()
    conn.close()

if __name__ == "__main__":
    init_db()
    print("Database initialized successfully at", DATABASE_PATH)
