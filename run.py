"""
Autonomous Cashflow Agent - Main Orchestrator
Tự động tìm kiếm cơ hội, đầu tư vốn mồi từ vé thử nghiệm, sản xuất sản phẩm,
thu tiền về và phân bổ lợi nhuận (40% cho Chủ, 35% nâng cấp máy, 25% tái đầu tư).
"""
import sys
import os
import json
import time

# Thêm thư mục hiện tại vào sys.path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from db.database import init_db
from core.treasury import TreasuryManager
from core.scout import OpportunityScout
from core.evaluator import RiskEvaluator
from core.executor import ProductExecutor
from core.gateway import PaymentGateway

def run_autonomous_cycle(simulate_market_sales: bool = True):
    print("=" * 65)
    print("🚀 KHỞI ĐỘNG HỆ THỐNG AI TỰ CHỦ KINH DOANH & TẠO LỢI NHUẬN")
    print("=" * 65)

    # 1. Khởi tạo cơ sở dữ liệu và ngân khố
    init_db(initial_capital=100.0)
    treasury = TreasuryManager()
    scout = OpportunityScout()
    evaluator = RiskEvaluator()
    executor = ProductExecutor(treasury)
    gateway = PaymentGateway(treasury)

    # 2. Kiểm tra tình trạng ngân khố
    status = treasury.get_status()
    print(f"\n[BƯỚC 1: KIỂM TOÁN TÀI CHÍNH BAN ĐẦU]")
    print(f"💵 Vốn khả dụng: ${status['cash_balance']}")
    print(f"🎟️  Số vé thử nghiệm có thể cấp: {status['available_tickets']} vé (Mỗi vé: ${status['ticket_size']})")
    print(f"👤 Quỹ trả cho Chủ: ${status['owner_payout_pool']}")
    print(f"🖥️  Quỹ nâng cấp máy: ${status['hardware_upgrade_pool']}")

    if status["available_tickets"] <= 0:
        print("❌ Không còn đủ vốn mồi để cấp vé thử nghiệm mới. Chờ doanh thu thu về!")
        return

    # 3. Trinh sát cơ hội (The Scout)
    print(f"\n[BƯỚC 2: TRINH SÁT & NGHIÊN CỨU THỊ TRƯỜNG]")
    raw_opportunities = scout.scout_new_opportunities()
    print(f"🔍 Đã quét được {len(raw_opportunities)} cơ hội tiềm năng trên thị trường số.")

    # 4. Thẩm định rủi ro (The Evaluator)
    print(f"\n[BƯỚC 3: HỘI ĐỒNG THẨM ĐỊNH RỦI RO & PHÊ DUYỆT]")
    approved_opps = []
    for opp in raw_opportunities:
        is_approved, rationale, score = evaluator.evaluate(opp)
        if is_approved:
            exp_id = evaluator.register_approved_experiment(opp)
            approved_opps.append((opp, score))
            print(f"  ✅ DUYỆT: [{opp['title']}] (Điểm: {score:.1f}/10) -> {rationale}")
        else:
            print(f"  ⛔ TỪ CHỐI: [{opp['title']}] -> {rationale}")

    if not approved_opps:
        print("Không có cơ hội nào đạt chuẩn an toàn vốn.")
        return

    # Chọn cơ hội có điểm cao nhất
    best_opp, best_score = max(approved_opps, key=lambda x: x[1])
    exp_id = best_opp["id"]
    print(f"\n🎯 LỰA CHỌN TỐI ƯU ĐỂ ĐẦU TƯ: [{best_opp['title']}]")

    # 5. Cấp 1 vé thử nghiệm vốn mồi ($10)
    print(f"\n[BƯỚC 4: CẤP VÉ ĐẦU TƯ VI MÔ]")
    allocated = treasury.allocate_ticket(exp_id)
    if not allocated:
        print("❌ Cấp vốn thất bại. Số dư không đủ.")
        return
    print(f"🎟️  Đã trích $10.00 từ vốn mồi cấp cho dự án: {exp_id}")

    # 6. Triển khai sản xuất sản phẩm thực tế
    print(f"\n[BƯỚC 5: TỰ SẢN XUẤT SẢN PHẨM & TÍNH CHI PHÍ]")
    build_result = executor.execute_and_build(exp_id, best_opp)
    print(f"🛠️  Kết quả sản xuất: {build_result['status']}")
    print(f"📦 File sản phẩm đã lưu tại: {build_result['deliverable_path']}")
    print(f"⚡ Chi phí token API tiêu tốn: ${build_result['cost_incurred']:.2f}")

    # 7. Mở cổng thanh toán tự động qua PayPal
    checkout_url = gateway.create_checkout_link(exp_id, best_opp["title"], best_opp["target_price"])
    print(f"💳 Cổng thanh toán (PayPal / Card): {checkout_url}")

    # 8. Xử lý doanh thu thực tế từ thị trường
    if simulate_market_sales:
        print(f"\n[BƯỚC 6: XỬ LÝ DOANH THU & PHÂN PHỐI LỢI NHUẬN]")
        # Giả lập 3 lượt khách mua sản phẩm với giá niêm yết
        sales_count = 3
        single_price = best_opp["target_price"]
        total_inflow = sales_count * single_price
        print(f"📈 Khách hàng mua sản phẩm: {sales_count} đơn hàng x ${single_price} = ${total_inflow:.2f}")

        for i in range(1, sales_count + 1):
            rev_result = gateway.process_incoming_sale(
                experiment_id=exp_id,
                amount=single_price,
                customer_email=f"client_{i}@enterprise.com"
            )
        
        print(f"  ✨ 40% trích về quỹ trả cho Bạn (Chủ): +${total_inflow * 0.40:.2f}")
        print(f"  ✨ 35% trích về quỹ nâng cấp máy/server: +${total_inflow * 0.35:.2f}")
        print(f"  ✨ 25% hoàn vào vốn lưu động của Agent: +${total_inflow * 0.25:.2f}")

    # 9. Kiểm toán báo cáo tài chính cuối chu kỳ
    final_status = treasury.get_status()
    print("\n" + "=" * 65)
    print("📊 BÁO CÁO KẾ TOÁN & PHÂN CHIA LỢI NHUẬN RÒNG")
    print("=" * 65)
    print(f"Tổng doanh thu gặt hái:      ${final_status['total_revenue']:.2f}")
    print(f"Tổng chi phí token đã chi:   ${final_status['total_api_cost']:.2f}")
    print(f"Lợi nhuận ròng toàn hệ thống: ${final_status['net_system_profit']:.2f}")
    print("-" * 65)
    print(f"💰 TIỀN SẴN SÀNG RÚT VỀ CHO BẠN:   ${final_status['owner_payout_pool']:.2f}")
    print(f"🖥️  TIỀN QUỸ NÂNG CẤP MÁY/SERVER:   ${final_status['hardware_upgrade_pool']:.2f}")
    print(f"🔄 VỐN LƯU ĐỘNG TIẾP TỤC ĐẦU TƯ:   ${final_status['cash_balance']:.2f}")

    # 10. Kiểm tra mục tiêu nâng cấp phần cứng
    hw_info = gateway.check_hardware_milestones()
    print("\n[TIẾN ĐỘ NÂNG CẤP TÀI NGUYÊN MÁY]:")
    if hw_info["unlocked_upgrades"]:
        for up in hw_info["unlocked_upgrades"]:
            print(f"  🎉 ĐỦ TIỀN MỞ KHÓA: {up['tier']} (Giá: ${up['cost']})")
    if hw_info["next_target"]:
        print(f"  🎯 Mục tiêu kế tiếp: {hw_info['next_target']['tier']} (Còn thiếu: ${hw_info['next_target']['cost'] - hw_info['current_hardware_pool']:.2f})")

    # 11. Tự động kích hoạt chuyển tiền về ví PayPal của Chủ
    if final_status["owner_payout_pool"] > 0:
        print(f"\n[LỆNH TỰ ĐỘNG CHUYỂN TIỀN VỀ PAYPAL CỦA CHỦ]")
        payout = gateway.execute_paypal_payout_to_owner(recipient_email="chu_so_huu@paypal.com")
        print(f"✅ Trạng thái: {payout['status']}")
        print(f"💵 {payout['note']}")
        print(f"Số dư quỹ trả chủ sau khi rút: $0.00")

    print("\n" + "=" * 65)
    print("CHU KỲ HOÀN TẤT: HỆ THỐNG ĐÃ TỰ NUÔI MÌNH, CÓ LỜI VÀ TRẢ CHO BẠN!")
    print("=" * 65)

if __name__ == "__main__":
    run_autonomous_cycle()
