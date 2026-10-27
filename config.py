"""
Configuration for Autonomous Cashflow Agent
"""
import os
from dataclasses import dataclass

@dataclass
class TreasuryConfig:
    # Vốn ban đầu cấp cho Agent (USD)
    INITIAL_CAPITAL: float = 100.0
    
    # Giá trị mỗi vé thử nghiệm vi mô (USD)
    TICKET_SIZE: float = 10.0
    
    # Tỷ lệ phân bổ lợi nhuận ròng
    OWNER_DIVIDEND_RATIO: float = 0.40      # 40% chuyển về tài khoản của bạn (Chủ)
    HARDWARE_UPGRADE_RATIO: float = 0.35    # 35% tích lũy nâng cấp máy / server / GPU
    REINVESTMENT_RATIO: float = 0.25        # 25% tái đầu tư làm vốn lưu động
    
    # Ngưỡng an toàn (Circuit Breakers)
    MAX_CONCURRENT_EXPERIMENTS: int = 3     # Tối đa 3 thử nghiệm chạy cùng lúc
    HARD_STOP_LOSS_PER_TICKET: float = 10.0 # Cắt lỗ ngay nếu tiêu hết 1 vé mà không có doanh thu

@dataclass
class ModelCostConfig:
    # Chi phí ước tính cho 1k tokens (để tính toán chi phí vận hành chính xác)
    # Gemini 1.5 Flash / Flash Lite: ~$0.000075 / 1k input, $0.0003 / 1k output
    INPUT_COST_PER_1K: float = 0.0001
    OUTPUT_COST_PER_1K: float = 0.0004

DATABASE_PATH = os.path.join(os.path.dirname(__file__), "db", "cashflow.db")
PRODUCTS_DIR = os.path.join(os.path.dirname(__file__), "products")
