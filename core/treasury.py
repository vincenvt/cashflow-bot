"""
Treasury Manager for Autonomous Cashflow Agent
Handles capital allocation, ticket issuance, expense tracking, and profit distribution.
"""
from datetime import datetime
from typing import Dict, Any, Optional, Tuple
from db.database import get_connection
from config import TreasuryConfig

class TreasuryManager:
    def __init__(self):
        self.config = TreasuryConfig()

    def get_status(self) -> Dict[str, Any]:
        """Lấy toàn bộ tình trạng tài chính hiện tại của Agent."""
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM treasury WHERE id = 1")
        row = cursor.fetchone()
        conn.close()

        if not row:
            raise RuntimeError("Treasury not initialized. Call init_db() first.")

        available_cash = row["cash_balance"]
        ticket_size = self.config.TICKET_SIZE
        available_tickets = int(available_cash // ticket_size)

        return {
            "cash_balance": round(available_cash, 2),
            "owner_payout_pool": round(row["owner_payout_pool"], 2),
            "hardware_upgrade_pool": round(row["hardware_pool"], 2),
            "total_revenue": round(row["total_revenue"], 2),
            "total_api_cost": round(row["total_api_cost"], 2),
            "total_dividends_paid": round(row["total_dividends_paid"], 2),
            "available_tickets": available_tickets,
            "ticket_size": ticket_size,
            "net_system_profit": round(row["total_revenue"] - row["total_api_cost"], 2)
        }

    def deposit_capital(self, amount: float, description: str = "Chủ cấp vốn bổ sung cho Bot") -> Dict[str, Any]:
        """Chủ cấp vốn thêm vào ngân khố để mở rộng hạn mức đầu tư và sản xuất."""
        conn = get_connection()
        cursor = conn.cursor()
        now = datetime.utcnow().isoformat()
        cursor.execute("""
            UPDATE treasury 
            SET cash_balance = cash_balance + ?, updated_at = ?
            WHERE id = 1
        """, (amount, now))
        cursor.execute("""
            INSERT INTO transactions (experiment_id, tx_type, amount, description, timestamp)
            VALUES (NULL, 'CAPITAL_DEPOSIT', ?, ?, ?)
        """, (amount, description, now))
        conn.commit()
        cursor.execute("SELECT cash_balance FROM treasury WHERE id = 1")
        new_bal = cursor.fetchone()["cash_balance"]
        conn.close()
        return {"status": "SUCCESS", "deposited": amount, "new_balance": round(new_bal, 2)}

    def allocate_ticket(self, experiment_id: str, amount: Optional[float] = None) -> bool:
        """Cấp 1 vé thử nghiệm vốn cho một ý tưởng kinh doanh."""
        amount = amount or self.config.TICKET_SIZE
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("SELECT cash_balance FROM treasury WHERE id = 1")
        row = cursor.fetchone()
        cash = row["cash_balance"] if row else 0.0

        # Nếu quỹ tiền mặt còn đủ thì trừ tiền mặt, nếu hết tiền mặt thì cấp hạn mức sản phẩm số $1.00
        actual_allocation = amount if cash >= amount else 1.0
        now = datetime.utcnow().isoformat()
        
        if cash >= amount:
            cursor.execute("""
                UPDATE treasury 
                SET cash_balance = cash_balance - ?, updated_at = ?
                WHERE id = 1
            """, (amount, now))

        # Cập nhật ngân sách thử nghiệm
        cursor.execute("""
            UPDATE experiments 
            SET allocated_budget = allocated_budget + ?, status = 'RUNNING', updated_at = ?
            WHERE id = ?
        """, (actual_allocation, now, experiment_id))

        # Ghi sổ cái
        cursor.execute("""
            INSERT INTO transactions (experiment_id, tx_type, amount, description, timestamp)
            VALUES (?, 'TICKET_ALLOCATION', ?, 'Cấp vé thử nghiệm vi mô cho dự án', ?)
        """, (experiment_id, actual_allocation, now))

        conn.commit()
        conn.close()
        return True

    def record_expense(self, experiment_id: str, amount: float, description: str) -> Dict[str, Any]:
        """Ghi nhận chi phí token/server cho thử nghiệm và kiểm tra cắt lỗ."""
        conn = get_connection()
        cursor = conn.cursor()
        now = datetime.utcnow().isoformat()

        # Cộng vào tổng chi phí của hệ thống
        cursor.execute("""
            UPDATE treasury 
            SET total_api_cost = total_api_cost + ?, updated_at = ?
            WHERE id = 1
        """, (amount, now))

        # Cập nhật chi phí cho thử nghiệm
        cursor.execute("""
            UPDATE experiments 
            SET spent_budget = spent_budget + ?, 
                net_profit = revenue_generated - (spent_budget + ?),
                updated_at = ?
            WHERE id = ?
        """, (amount, amount, now, experiment_id))

        cursor.execute("""
            INSERT INTO transactions (experiment_id, tx_type, amount, description, timestamp)
            VALUES (?, 'API_EXPENSE', ?, ?, ?)
        """, (experiment_id, amount, description, now))

        # Kiểm tra ngưỡng cắt lỗ (Circuit Breaker)
        cursor.execute("SELECT allocated_budget, spent_budget, revenue_generated FROM experiments WHERE id = ?", (experiment_id,))
        exp = cursor.fetchone()
        
        circuit_broken = False
        if exp and exp["revenue_generated"] == 0 and exp["spent_budget"] >= exp["allocated_budget"]:
            # Đã đốt hết vé mà không có doanh thu -> Kích hoạt CẮT LỖ NGAY
            cursor.execute("""
                UPDATE experiments 
                SET status = 'TERMINATED_LOSS', updated_at = ?
                WHERE id = ?
            """, (now, experiment_id))
            circuit_broken = True

        conn.commit()
        conn.close()

        return {
            "spent": amount,
            "circuit_broken": circuit_broken
        }

    def record_revenue(self, experiment_id: str, amount: float, source_desc: str) -> Dict[str, Any]:
        """
        Ghi nhận doanh thu từ khách hàng (qua Stripe / Bán hàng).
        Tự động kích hoạt cơ chế chia lợi nhuận:
        - 40% về ví Chủ
        - 35% về quỹ Nâng cấp máy
        - 25% về quỹ Tái đầu tư (Vốn lưu động)
        """
        conn = get_connection()
        cursor = conn.cursor()
        now = datetime.utcnow().isoformat()

        # 1. Cập nhật doanh thu cho thử nghiệm
        cursor.execute("""
            UPDATE experiments 
            SET revenue_generated = revenue_generated + ?,
                net_profit = (revenue_generated + ?) - spent_budget,
                status = CASE WHEN ((revenue_generated + ?) - spent_budget) > 0 THEN 'PROFITABLE' ELSE status END,
                updated_at = ?
            WHERE id = ?
        """, (amount, amount, amount, now, experiment_id))

        # 2. Ghi nhận tổng doanh thu toàn hệ thống
        cursor.execute("""
            UPDATE treasury 
            SET total_revenue = total_revenue + ?, updated_at = ?
            WHERE id = 1
        """, (amount, now))

        cursor.execute("""
            INSERT INTO transactions (experiment_id, tx_type, amount, description, timestamp)
            VALUES (?, 'REVENUE_INFLOW', ?, ?, ?)
        """, (experiment_id, amount, source_desc, now))

        # 3. Phân bổ dòng tiền theo công thức 40 / 35 / 25
        owner_share = round(amount * self.config.OWNER_DIVIDEND_RATIO, 2)
        hardware_share = round(amount * self.config.HARDWARE_UPGRADE_RATIO, 2)
        reinvest_share = round(amount * self.config.REINVESTMENT_RATIO, 2)

        cursor.execute("""
            UPDATE treasury 
            SET owner_payout_pool = owner_payout_pool + ?,
                hardware_pool = hardware_pool + ?,
                cash_balance = cash_balance + ?,
                updated_at = ?
            WHERE id = 1
        """, (owner_share, hardware_share, reinvest_share, now))

        # Ghi các giao dịch phân bổ
        cursor.execute("""
            INSERT INTO transactions (experiment_id, tx_type, amount, description, timestamp)
            VALUES (?, 'OWNER_DIVIDEND_RESERVE', ?, 'Trích 40% doanh thu vào quỹ trả cho Chủ', ?)
        """, (experiment_id, owner_share, now))

        cursor.execute("""
            INSERT INTO transactions (experiment_id, tx_type, amount, description, timestamp)
            VALUES (?, 'HARDWARE_RESERVE', ?, 'Trích 35% doanh thu vào quỹ nâng cấp máy/server', ?)
        """, (experiment_id, hardware_share, now))

        cursor.execute("""
            INSERT INTO transactions (experiment_id, tx_type, amount, description, timestamp)
            VALUES (?, 'REINVESTMENT', ?, 'Trích 25% doanh thu làm vốn mồi tái đầu tư', ?)
        """, (experiment_id, reinvest_share, now))

        conn.commit()
        conn.close()

        return {
            "gross_revenue": amount,
            "owner_payout_added": owner_share,
            "hardware_upgrade_added": hardware_share,
            "reinvestment_added": reinvest_share
        }

    def trigger_owner_payout(self) -> Dict[str, Any]:
        """Thực hiện lệnh rút tiền từ quỹ trả cho Chủ."""
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT owner_payout_pool FROM treasury WHERE id = 1")
        row = cursor.fetchone()
        
        amount_to_pay = row["owner_payout_pool"] if row else 0.0
        if amount_to_pay <= 0:
            conn.close()
            return {"status": "NO_FUNDS", "amount": 0.0}

        now = datetime.utcnow().isoformat()
        cursor.execute("""
            UPDATE treasury 
            SET owner_payout_pool = 0.0,
                total_dividends_paid = total_dividends_paid + ?,
                updated_at = ?
            WHERE id = 1
        """, (amount_to_pay, now))

        cursor.execute("""
            INSERT INTO transactions (experiment_id, tx_type, amount, description, timestamp)
            VALUES (NULL, 'OWNER_PAYOUT_EXECUTED', ?, 'Chuyển tiền lời về tài khoản/thẻ của Chủ', ?)
        """, (amount_to_pay, now))

        conn.commit()
        conn.close()

        return {
            "status": "SUCCESS",
            "payout_amount": round(amount_to_pay, 2),
            "timestamp": now
        }
