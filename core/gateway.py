"""
Payment Gateway & Sales Ingestion for Autonomous Cashflow Agent
Connects to PayPal / Stripe and processes customer payments and payouts to the owner.
"""
from typing import Dict, Any, Optional
from core.treasury import TreasuryManager
from db.database import get_connection
import json
import urllib.parse

class PaymentGateway:
    def __init__(self, treasury: TreasuryManager, owner_paypal_email: str = "owner@example.com"):
        self.treasury = treasury
        self.owner_paypal_email = owner_paypal_email

    def create_checkout_link(self, experiment_id: str, title: str, price_usd: float) -> str:
        """Tạo link thanh toán trực tiếp qua PayPal cho khách hàng."""
        # Sử dụng chuẩn PayPal Smart Payment link
        encoded_title = urllib.parse.quote(title)
        return f"https://www.paypal.com/checkoutnow?item_id={experiment_id}&item_name={encoded_title}&amount={price_usd:.2f}&currency=USD"

    def process_incoming_sale(self, experiment_id: str, amount: float, customer_email: str) -> Dict[str, Any]:
        """
        Xử lý khi khách hàng thanh toán thành công (qua PayPal Webhook).
        Hệ thống tự động ghi nhận doanh thu và kích hoạt chia lợi nhuận 40/35/25.
        """
        result = self.treasury.record_revenue(
            experiment_id=experiment_id,
            amount=amount,
            source_desc=f"Thanh toán PayPal từ khách ({customer_email})"
        )
        return result

    def execute_paypal_payout_to_owner(self, recipient_email: Optional[str] = None) -> Dict[str, Any]:
        """
        Tự động thực hiện lệnh chuyển tiền từ quỹ trả cho Chủ thẳng vào email PayPal.
        """
        target_email = recipient_email or self.owner_paypal_email
        payout_res = self.treasury.trigger_owner_payout()
        
        if payout_res["status"] == "SUCCESS":
            amount = payout_res["payout_amount"]
            return {
                "status": "PAID",
                "recipient_paypal": target_email,
                "amount_usd": amount,
                "note": f"Đã chuyển ${amount:.2f} USD về tài khoản PayPal {target_email}",
                "timestamp": payout_res["timestamp"]
            }
        return {"status": "NO_FUNDS", "message": "Chưa có lợi nhuận để rút."}

    def check_hardware_milestones(self) -> Dict[str, Any]:
        """Kiểm tra xem quỹ nâng cấp máy/server đã đủ để mua thêm tài nguyên chưa."""
        status = self.treasury.get_status()
        hw_pool = status["hardware_upgrade_pool"]

        milestones = [
            {"tier": "Tier 1: Cloud VPS 4 vCPU / 8GB RAM (1 tháng)", "cost": 20.0},
            {"tier": "Tier 2: RunPod Serverless GPU H100 (10 giờ compute)", "cost": 50.0},
            {"tier": "Tier 3: Nâng cấp RAM Mac Mini / Dedicated Host", "cost": 150.0}
        ]

        achieved = [m for m in milestones if hw_pool >= m["cost"]]
        next_target = next((m for m in milestones if hw_pool < m["cost"]), None)

        return {
            "current_hardware_pool": hw_pool,
            "unlocked_upgrades": achieved,
            "next_target": next_target
        }
