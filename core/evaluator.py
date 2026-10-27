"""
Evaluator for Autonomous Cashflow Agent
Assesses feasibility, ROI margin, token costs, and risk before allocating capital.
"""
import json
from datetime import datetime
from typing import Dict, Any, Tuple
from db.database import get_connection
from config import TreasuryConfig

class RiskEvaluator:
    def __init__(self):
        self.ticket_limit = TreasuryConfig.TICKET_SIZE

    def evaluate(self, opportunity: Dict[str, Any]) -> Tuple[bool, str, float]:
        """
        Đánh giá nghiêm ngặt cơ hội:
        1. Chi phí token phải nằm gọn trong ngân sách 1 vé ($10).
        2. Tỷ suất giá bán trên chi phí sản xuất phải đạt tối thiểu 3x (Biên lợi nhuận gộp >= 66%).
        3. Điểm nhu cầu thị trường phải đạt tối thiểu 7.5/10.
        """
        cost = opportunity["estimated_token_cost"]
        price = opportunity["target_price"]
        demand = opportunity["demand_score"]

        if cost > self.ticket_limit:
            return False, f"Chi phí sản xuất (${cost}) vượt quá ngân sách 1 vé (${self.ticket_limit})", 0.0

        roi_multiplier = price / cost if cost > 0 else 0
        if roi_multiplier < 3.0:
            return False, f"Biên lợi nhuận không đủ hấp dẫn ({roi_multiplier:.1f}x < 3.0x)", roi_multiplier

        if demand < 7.5:
            return False, f"Điểm nhu cầu thị trường quá thấp ({demand} < 7.5)", roi_multiplier

        # Chấm điểm tổng hợp
        composite_score = (demand * 0.6) + (min(roi_multiplier, 15.0) * 0.4)
        return True, "Cơ hội đạt tiêu chuẩn sinh lời cao và rủi ro thấp.", composite_score

    def register_approved_experiment(self, opportunity: Dict[str, Any]) -> str:
        """Đăng ký thử nghiệm vào cơ sở dữ liệu sau khi được duyệt."""
        conn = get_connection()
        cursor = conn.cursor()
        now = datetime.utcnow().isoformat()

        cursor.execute("""
            INSERT INTO experiments (
                id, title, niche, deliverable_type, status, 
                allocated_budget, spent_budget, revenue_generated, net_profit, 
                metadata_json, created_at, updated_at
            ) VALUES (?, ?, ?, ?, 'APPROVED', 0.0, 0.0, 0.0, 0.0, ?, ?, ?)
        """, (
            opportunity["id"],
            opportunity["title"],
            opportunity["niche"],
            opportunity["deliverable_type"],
            json.dumps(opportunity, ensure_ascii=False),
            now,
            now
        ))

        conn.commit()
        conn.close()
        return opportunity["id"]
