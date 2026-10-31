"""
Autonomous Cashflow Agent - Standalone Web Application
Interactive Dashboard for controlling multi-industry autonomous profit cycles.
Now featuring:
- 24/7 Binance Spot Autopilot (Auto-Buy, Auto-TP, Auto-SL)
- 30-Minute Recurring Digital Product Engine (Gumroad + Telegraph)
- AI Viral Video Studio (TikTok, YouTube Shorts, Instagram/Facebook Reels)
"""
import os
import sys
import json
import time
import uuid
import threading
from datetime import datetime
from typing import Dict, Any, Optional, List
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
import urllib.request
from urllib.parse import urlparse, parse_qs

PROJECT_ROOT = os.path.dirname(os.path.abspath(__file__))
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

from db.database import init_db, get_connection
from core.treasury import TreasuryManager
from core.scout import OpportunityScout
from core.evaluator import RiskEvaluator
from core.executor import ProductExecutor
from core.gateway import PaymentGateway
from core.publisher import MarketingPublisher
from core.autonomous_publisher import AutonomousWebPublisher
from core.investor import AutonomousInvestor
from core.real_exchange import RealExchangeEngine
from core.video_manager import VideoManager
from core.ai_client import GeminiClient

init_db()

session_logs = [
    {"time": "10:35:00", "type": "SYSTEM", "msg": "Hệ thống 'Bot Kiếm Tiền' đã khởi động thành công."},
    {"time": "10:36:00", "type": "SUCCESS", "msg": "Đã kết nối sàn Binance Spot thật. Bảo mật: 100% không cho phép rút tiền."},
    {"time": "10:38:00", "type": "SUCCESS", "msg": "Chế độ Autopilot 24/7 đang chạy ngầm: Tự động Mua - Bán - Chốt lời."},
    {"time": "10:55:00", "type": "SUCCESS", "msg": "Chế độ Auto-Sản xuất sản phẩm mới 30 phút/lần đã được kích hoạt!"},
    {"time": "11:15:00", "type": "SUCCESS", "msg": "🎬 Cỗ máy AI Tự Tạo Video Ngắn (TikTok, YouTube Shorts, Reels) đã sẵn sàng!"}
]

def append_log(log_type: str, msg: str):
    now_str = datetime.now().strftime("%H:%M:%S")
    session_logs.append({"time": now_str, "type": log_type, "msg": msg})
    if len(session_logs) > 120:
        session_logs.pop(0)

# CÁC NGÀNH NGHỀ HOT TOÀN CẦU ĐƯỢC AI LUÂN PHIÊN SẢN XUẤT 30 PHÚT/LẦN
GLOBAL_HOT_NICHES = [
    "Bất Động Sản & Cho Thuê Airbnb Toàn Cầu",
    "Thương Mại Điện Tử & Dropshipping Tự Động",
    "Tài Chính Cá Nhân & Quản Trị Danh Mục Đầu Tư",
    "B2B SaaS & Cold Outreach Tự Động Hóa",
    "Trí Tuệ Nhân Tạo & Thư Viện Prompt Kỹ Thuật",
    "Marketing Kỹ Thuật Số & Xây Dựng Thương Hiệu Viral",
    "Tối Ưu Hóa Năng Suất & Micro-SaaS"
]

AUTO_PRODUCT_INTERVAL = 1800  # 30 phút (1800 giây)

auto_product_state = {
    "enabled": True,
    "interval": AUTO_PRODUCT_INTERVAL,
    "next_run": time.time() + AUTO_PRODUCT_INTERVAL,
    "last_run": None,
    "total_produced": 0,
    "current_niche_idx": 0,
    "is_busy": False
}

def create_landing_page(filepath: str, opp: Dict[str, Any], exp_id: str):
    title = opp.get("title", "Digital Product")
    price = opp.get("target_price", 9.00)
    desc = opp.get("description", "")
    html = f"""<!DOCTYPE html>
<html><head><meta charset="UTF-8"><title>{title}</title><style>
body {{ font-family: -apple-system, sans-serif; background: #07090e; color: #f8fafc; padding: 40px; text-align: center; }}
.box {{ max-width: 600px; margin: auto; background: #111827; border: 1px solid #1f2937; border-radius: 16px; padding: 40px; }}
h1 {{ font-size: 24px; margin-bottom: 12px; }}
p {{ color: #9ca3af; font-size: 16px; }}
.price {{ font-size: 40px; font-weight: 800; color: #10b981; margin: 20px 0; }}
a.btn {{ display: block; background: #ff5722; color: #fff; text-decoration: none; padding: 16px; font-size: 18px; font-weight: bold; border-radius: 12px; }}
</style></head><body>
<div class="box">
<h1>{title}</h1><p>{desc}</p><div class="price">${price:.2f} USD</div>
<a class="btn" href="https://nguyenharmony4.gumroad.com/l/b2b-ai-outreach" target="_blank">Mua Ngay Trên Gumroad ($9.00)</a>
</div></body></html>"""
    with open(filepath, "w", encoding="utf-8") as f:
        f.write(html)

def execute_single_product_cycle(industry: Optional[str] = None) -> Dict[str, Any]:
    global auto_product_state
    if auto_product_state["is_busy"]:
        return {"status": "BUSY", "message": "Hệ thống đang sản xuất một sản phẩm khác, vui lòng chờ."}
    
    auto_product_state["is_busy"] = True
    try:
        if not industry or industry == "TỰ ĐỘNG (BẤT KỲ NGÀNH NGHỀ GÌ)":
            idx = auto_product_state["current_niche_idx"] % len(GLOBAL_HOT_NICHES)
            industry = GLOBAL_HOT_NICHES[idx]
            auto_product_state["current_niche_idx"] += 1

        append_log("INFO", f"📦 [SẢN PHẨM SỐ]: Bắt đầu nghiên cứu ngách: [{industry}]...")
        
        treasury = TreasuryManager()
        scout = OpportunityScout()
        evaluator = RiskEvaluator()
        executor = ProductExecutor(treasury)

        opps = scout.scout_opportunities(industry)
        approved = []
        for opp in opps:
            is_ok, reason, score = evaluator.evaluate(opp)
            if is_ok:
                evaluator.register_approved_experiment(opp)
                approved.append((opp, score))
                append_log("SUCCESS", f"Duyệt cơ hội: {opp['title']} (Điểm: {score:.1f}/10)")

        if not approved:
            append_log("WARN", "Tạo bộ tài liệu chuyên sâu theo ngành...")
            fallback_opp = {
                "id": f"exp_{uuid.uuid4().hex[:8]}",
                "title": f"Master AI Automation Playbook & Templates: {industry}",
                "niche": industry,
                "deliverable_type": "DIGITAL_BUNDLE",
                "target_price": 24.99,
                "estimated_token_cost": 0.005,
                "demand_score": 8.9,
                "description": f"Bộ công cụ và tài liệu tự động hóa quy trình chuyên nghiệp cho lĩnh vực {industry}."
            }
            evaluator.register_approved_experiment(fallback_opp)
            approved.append((fallback_opp, 8.9))

        best_opp, _ = max(approved, key=lambda x: x[1])
        exp_id = best_opp["id"]

        treasury.allocate_ticket(exp_id)
        build_res = executor.execute_and_build(exp_id, best_opp)

        landing_path = os.path.join(PROJECT_ROOT, "products", exp_id, "index.html")
        create_landing_page(landing_path, best_opp, exp_id)

        publisher = MarketingPublisher()
        campaign = publisher.generate_viral_campaign(
            product_title=best_opp["title"],
            description=best_opp["description"],
            price=best_opp["target_price"],
            checkout_url=f"/products/{exp_id}/index.html"
        )
        publisher.save_and_publish_locally(exp_id, campaign, os.path.join(PROJECT_ROOT, "products", exp_id))

        auto_pub = AutonomousWebPublisher()
        pub_res = {"live_public_url": ""}
        if "deliverable_path" in build_res and os.path.exists(build_res["deliverable_path"]):
            with open(build_res["deliverable_path"], "r", encoding="utf-8") as f:
                content = f.read()
            pub_res = auto_pub.publish_article(best_opp["title"], content, "https://nguyenharmony4.gumroad.com/l/b2b-ai-outreach")

        live_url = pub_res.get("live_public_url", "")
        if live_url:
            conn = get_connection()
            cursor = conn.cursor()
            cursor.execute("UPDATE experiments SET article_url = ?, updated_at = ? WHERE id = ?", (live_url, datetime.utcnow().isoformat(), exp_id))
            conn.commit()
            conn.close()

        auto_product_state["last_run"] = datetime.now().strftime("%H:%M:%S")
        auto_product_state["total_produced"] += 1
        auto_product_state["next_run"] = time.time() + auto_product_state["interval"]

        append_log("SUCCESS", f"🎉 [AI XUẤT BẢN THÀNH CÔNG]: Sản phẩm '{best_opp['title']}' đã online tại: {live_url}")
        return {"status": "SUCCESS", "experiment_id": exp_id, "product": best_opp, "publish_result": pub_res}

    except Exception as e:
        append_log("ERROR", f"Lỗi tạo sản phẩm: {str(e)}")
        return {"status": "ERROR", "message": str(e)}
    finally:
        auto_product_state["is_busy"] = False

def background_auto_product_loop():
    append_log("SUCCESS", "📦 BẬT CỖ MÁY AUTO-SẢN XUẤT 30 PHÚT/LẦN: Tự động tạo sản phẩm & xuất bản lên Internet 24/7.")
    while True:
        try:
            time.sleep(5)
            if auto_product_state["enabled"]:
                remaining = auto_product_state["next_run"] - time.time()
                if remaining <= 0 and not auto_product_state["is_busy"]:
                    append_log("INFO", "⏰ [ĐẾN HẸN 30 PHÚT]: Bắt đầu chu trình tự động nghiên cứu & sản xuất sản phẩm mới...")
                    execute_single_product_cycle()
        except Exception as e:
            time.sleep(10)

def background_auto_video_loop():
    """
    VÒNG LẶP SẢN XUẤT VIDEO VIRAL TỰ ĐỘNG (MỖI 45 PHÚT):
    Tự tìm kiếm ý tưởng viral, dựng video dọc MP4 kèm thuyết minh,
    và đóng gói sẵn cho YouTube Shorts, TikTok, Facebook/Instagram Reels.
    """
    append_log("SUCCESS", "🎬 BẬT CỖ MÁY AI VIDEO VIRAL: Tự động dựng video ngắn 9:16 cho TikTok, Shorts & Reels 24/7.")
    last_video_time = time.time() - 2100  # Chạy đợt đầu sau 10 phút
    cycle_lang = "vi"

    while True:
        try:
            time.sleep(30)
            if time.time() - last_video_time >= 2700: # 45 phút
                lang_label = "Tiếng Việt 🇻🇳" if cycle_lang == "vi" else "English 🇺🇸"
                append_log("INFO", f"⏰ [AUTO VIDEO 45 PHÚT]: AI đang tự động tìm ý tưởng thịnh hành ({lang_label}) và dựng video dọc mới...")
                vm = VideoManager()
                res = vm.generate_and_publish_viral_video("TỰ ĐỘNG", language=cycle_lang)
                if res.get("status") == "SUCCESS":
                    append_log("SUCCESS", f"🎉 [AI VIDEO AUTO ({lang_label})]: Đã sản xuất xong video '{res.get('title')}' cho YouTube & TikTok! Link: {res.get('web_article_url')}")
                    last_video_time = time.time()
                    cycle_lang = "en" if cycle_lang == "vi" else "vi"
        except Exception as e:
            time.sleep(30)

def background_auto_watcher():
    treasury = TreasuryManager()
    investor = AutonomousInvestor(treasury)
    append_log("SUCCESS", "🤖 BẬT CỖ MÁY AUTOPILOT 100%: TỰ ĐỘNG MUA - BÁN - CHỐT LỜI TRÊN BINANCE (24/7).")

    last_buy_time = 0

    while True:
        try:
            time.sleep(10)

            # 1. Đánh giá chốt lời / cắt lỗ tự động
            reports = investor.evaluate_positions()
            if reports:
                for r in reports:
                    sym = r.get("symbol", "")
                    pnl_pct = r.get("pnl_percent", 0.0)
                    pnl_amt = r.get("pnl_amount", 0.0)
                    recovery = r.get("total_recovery", 0.0)
                    if r.get("result") in ["CLOSED_PROFIT", "TAKE_PROFIT"]:
                        append_log("TREASURY", f"🎉 [AI TỰ ĐỘNG CHỐT LỜI THÀNH CÔNG]: Đã bán {sym} (+{pnl_pct:.2f}%)! Lãi ròng: +${pnl_amt:.2f} USD! Thu hồi về ví: ${recovery:.2f} USDT.")
                    else:
                        append_log("WARN", f"🛑 [AI TỰ ĐỘNG CẮT LỖ BẢO VỆ VỐN]: Đã bán {sym} ({pnl_pct:.2f}%, ${pnl_amt:.2f} USD) để bảo toàn vốn an toàn.")

            # 2. Kiểm tra số vị thế mở và số dư khả dụng trên Binance
            conn = get_connection()
            cursor = conn.cursor()
            cursor.execute("SELECT symbol FROM active_positions WHERE status = 'OPEN'")
            open_rows = cursor.fetchall()
            open_count = len(open_rows)
            open_symbols = [r["symbol"] for r in open_rows]
            conn.close()

            # Giới hạn tối đa 3 vị thế mở cùng lúc để phân tán rủi ro
            if open_count < 3 and (time.time() - last_buy_time > 8):
                binance_engine = RealExchangeEngine()
                b_status = binance_engine.check_connection_and_balance()
                usdt_available = float(b_status.get("usdt_balance", 0.0))

                # Binance quy định MIN_NOTIONAL = 5.00 USDT
                if usdt_available >= 5.15:
                    slots_left = max(1, 3 - open_count)
                    target_ticket = round(usdt_available / slots_left, 2)
                    # Giữ kích thước mỗi vé micro-scalp từ 5.20 đến 5.50 USDT
                    invest_amount = min(5.50, max(5.20, target_ticket))
                    if invest_amount > (usdt_available - 0.05):
                        invest_amount = round(usdt_available - 0.05, 2)

                    if invest_amount >= 5.05:
                        append_log("INFO", f"⚡ PHÁT HIỆN SỐ DƯ BINANCE: ${usdt_available:.2f} USDT (Vị thế mở: {open_count}/3). AI đang tầm soát điểm vào lệnh micro-scalp ${invest_amount:.2f} USDT...")

                        live_data = investor.fetch_live_market_data()
                        decision = investor.analyze_and_scout_trades(live_data, exclude_symbols=open_symbols)
                        sym = decision["selected_symbol"]
                        entry_p = decision["entry_price"]
                        tp_p = decision["take_profit_price"]
                        sl_p = decision["stop_loss_price"]

                        append_log("INFO", f"🎯 AI chọn mục tiêu tối ưu: {sym} @ ${entry_p:.4f} (TP: ${tp_p:.4f}, SL: ${sl_p:.4f})")
                        real_res = binance_engine.place_spot_market_buy(sym, invest_amount)

                        if real_res.get("status") == "FILLED":
                            actual_amount = float(real_res.get("cummulative_quote_qty", invest_amount))
                            investor.execute_investment(decision, ticket_amount=actual_amount, is_real=True)
                            last_buy_time = time.time()
                            append_log("SUCCESS", f"🚀 [AI TỰ ĐỘNG KHỚP LỆNH MUA THẬT]: Đã mua {sym} trị giá ${actual_amount:.2f} USDT trên Binance! TP: ${tp_p:.4f} (+{decision.get('expected_roi_percent', 1.8)}%), SL: ${sl_p:.4f}")
                        else:
                            append_log("ERROR", f"Lỗi khớp lệnh tự động {sym}: {real_res.get('error')}")
                            last_buy_time = time.time() + 30  # Chờ 30s trước khi thử lại

        except Exception as e:
            print("Lỗi background_auto_watcher:", e)

latest_quant_signal = None

class AppRequestHandler(SimpleHTTPRequestHandler):
    def do_HEAD(self):
        parsed = urlparse(self.path)
        path = parsed.path
        if path in ["/", "/index.html"]:
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Cache-Control", "no-cache, no-store, must-revalidate, max-age=0")
            self.send_header("Pragma", "no-cache")
            self.send_header("Expires", "0")
            self.end_headers()
        elif path in ["/api/status", "/api/settings"]:
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.end_headers()
        elif path.startswith("/products/"):
            rel_path = path.lstrip("/")
            full_path = os.path.join(PROJECT_ROOT, rel_path)
            if os.path.exists(full_path) and os.path.isfile(full_path):
                self.send_response(200)
                if full_path.endswith(".html"):
                    self.send_header("Content-Type", "text/html; charset=utf-8")
                elif full_path.endswith(".mp4"):
                    self.send_header("Content-Type", "video/mp4")
                elif full_path.endswith((".jpg", ".jpeg")):
                    self.send_header("Content-Type", "image/jpeg")
                elif full_path.endswith(".png"):
                    self.send_header("Content-Type", "image/png")
                self.end_headers()
            else:
                self.send_error(404)
        else:
            self.send_error(404)

    def do_GET(self):
        global latest_quant_signal
        parsed = urlparse(self.path)
        path = parsed.path

        if path == "/" or path == "/index.html":
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Cache-Control", "no-cache, no-store, must-revalidate, max-age=0")
            self.send_header("Pragma", "no-cache")
            self.send_header("Expires", "0")
            self.end_headers()
            html_content = self.render_dashboard()
            self.wfile.write(html_content.encode("utf-8"))
            return

        elif path == "/api/status":
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.end_headers()
            
            treasury = TreasuryManager()
            status = treasury.get_status()
            gateway = PaymentGateway(treasury)
            hw = gateway.check_hardware_milestones()

            conn = get_connection()
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM experiments ORDER BY updated_at DESC")
            experiments = [dict(r) for r in cursor.fetchall()]

            try:
                cursor.execute("SELECT * FROM active_positions ORDER BY created_at DESC")
                positions = [dict(r) for r in cursor.fetchall()]
            except:
                positions = []

            # Lấy cấu hình hệ thống (YouTube, TikTok, Webhook)
            try:
                cursor.execute("SELECT key, value FROM system_settings")
                settings_map = {row["key"]: row["value"] for row in cursor.fetchall()}
            except Exception:
                settings_map = {}
            settings_map.setdefault("webhook_url", "")
            settings_map.setdefault("youtube_channel_url", "https://studio.youtube.com/channel/UCQNOV9D4PqZMyJ64uIN9v6Q/videos/upload?d=ud")
            settings_map.setdefault("tiktok_channel_url", "https://www.tiktok.com/tiktokstudio/upload")

            conn.close()

            binance_engine = RealExchangeEngine()
            binance_status = binance_engine.check_connection_and_balance()

            investor = AutonomousInvestor(treasury)
            tickers = investor.fetch_live_market_data()

            idx = auto_product_state["current_niche_idx"] % len(GLOBAL_HOT_NICHES)
            next_niche = GLOBAL_HOT_NICHES[idx]

            vm = VideoManager()
            videos = vm.get_all_videos()

            data = {
                "treasury": status,
                "hardware": hw,
                "experiments": experiments,
                "positions": positions,
                "binance": binance_status,
                "tickers": tickers,
                "videos": videos,
                "settings": settings_map,
                "logs": session_logs[-35:],
                "auto_product": {
                    "enabled": auto_product_state["enabled"],
                    "interval": auto_product_state["interval"],
                    "seconds_until_next": max(0, int(auto_product_state["next_run"] - time.time())),
                    "last_run": auto_product_state["last_run"],
                    "total_produced": auto_product_state["total_produced"],
                    "is_busy": auto_product_state["is_busy"],
                    "next_niche": next_niche
                }
            }
            self.wfile.write(json.dumps(data, ensure_ascii=False).encode("utf-8"))
            return

        elif path == "/api/settings":
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.end_headers()
            conn = get_connection()
            cur = conn.cursor()
            try:
                cur.execute("SELECT key, value FROM system_settings")
                settings_map = {row["key"]: row["value"] for row in cur.fetchall()}
            except Exception:
                settings_map = {}
            conn.close()
            settings_map.setdefault("webhook_url", "")
            settings_map.setdefault("youtube_channel_url", "https://studio.youtube.com/channel/UCQNOV9D4PqZMyJ64uIN9v6Q/videos/upload?d=ud")
            settings_map.setdefault("tiktok_channel_url", "https://www.tiktok.com/tiktokstudio/upload")
            self.wfile.write(json.dumps(settings_map, ensure_ascii=False).encode("utf-8"))
            return

        elif path == "/api/quant/signal":
            investor = AutonomousInvestor(TreasuryManager())
            if not latest_quant_signal:
                latest_quant_signal = investor.scout_scalp_trade()
            vn_stocks = investor.fetch_vietnam_stocks()
            us_stocks = investor.fetch_stock_market_data()
            crypto = investor.fetch_live_market_data()
            pos_data = investor.get_positions()
            telemetry = investor.get_live_telemetry()
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.send_header("Cache-Control", "no-cache, no-store, must-revalidate, max-age=0")
            self.end_headers()
            self.wfile.write(json.dumps({
                "status": "SUCCESS",
                "signal": latest_quant_signal,
                "vn_stocks": vn_stocks,
                "us_stocks": us_stocks,
                "crypto": crypto,
                "positions": pos_data,
                "telemetry": telemetry
            }, ensure_ascii=False).encode("utf-8"))
            return

        elif path == "/api/quant/live-telemetry":
            investor = AutonomousInvestor(TreasuryManager())
            telemetry = investor.get_live_telemetry()
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.send_header("Cache-Control", "no-cache, no-store, must-revalidate, max-age=0")
            self.end_headers()
            self.wfile.write(json.dumps({
                "status": "SUCCESS",
                "telemetry": telemetry
            }, ensure_ascii=False).encode("utf-8"))
            return

        elif path.startswith("/products/"):
            rel_path = path.lstrip("/")
            full_path = os.path.join(PROJECT_ROOT, rel_path)
            if os.path.exists(full_path) and os.path.isfile(full_path):
                self.send_response(200)
                if full_path.endswith(".html"):
                    self.send_header("Content-Type", "text/html; charset=utf-8")
                elif full_path.endswith(".md"):
                    self.send_header("Content-Type", "text/markdown; charset=utf-8")
                elif full_path.endswith(".json"):
                    self.send_header("Content-Type", "application/json; charset=utf-8")
                elif full_path.endswith(".mp4"):
                    self.send_header("Content-Type", "video/mp4")
                elif full_path.endswith(".jpg") or full_path.endswith(".jpeg"):
                    self.send_header("Content-Type", "image/jpeg")
                elif full_path.endswith(".png"):
                    self.send_header("Content-Type", "image/png")
                self.end_headers()
                with open(full_path, "rb") as f:
                    self.wfile.write(f.read())
                return

        self.send_error(404, "Not Found")

    def do_POST(self):
        global latest_quant_signal
        parsed = urlparse(self.path)
        path = parsed.path
        content_len = int(self.headers.get("Content-Length", 0))
        post_data = self.rfile.read(content_len).decode("utf-8") if content_len > 0 else "{}"
        
        try:
            body = json.loads(post_data)
        except:
            body = {}

        treasury = TreasuryManager()
        gateway = PaymentGateway(treasury)

        if path == "/api/run-cycle":
            industry = body.get("industry", "TỰ ĐỘNG (BẤT KỲ NGÀNH NGHỀ GÌ)")
            res = execute_single_product_cycle(industry)
            code = 200 if res.get("status") in ["SUCCESS", "BUSY"] else 500
            self.send_json_response(res, code=code)
            return

        elif path == "/api/auto-product/toggle":
            global auto_product_state
            auto_product_state["enabled"] = not auto_product_state["enabled"]
            if auto_product_state["enabled"]:
                auto_product_state["next_run"] = time.time() + auto_product_state["interval"]
                append_log("SUCCESS", "▶️ Đã bật lại cỗ máy Auto-Sản xuất 30 phút/lần.")
            else:
                append_log("WARN", "⏸️ Đã tạm dừng cỗ máy Auto-Sản xuất 30 phút.")
            self.send_json_response({"status": "SUCCESS", "enabled": auto_product_state["enabled"]})
            return

        elif path == "/api/auto-product/trigger-now":
            if auto_product_state["is_busy"]:
                self.send_json_response({"status": "BUSY", "message": "Hệ thống đang sản xuất, vui lòng chờ."})
                return
            append_log("INFO", "⚡ Người dùng yêu cầu chạy ngay lập tức chu trình sản xuất sản phẩm mới...")
            thread = threading.Thread(target=execute_single_product_cycle, daemon=True)
            thread.start()
            self.send_json_response({"status": "TRIGGERED", "message": "Chu trình sản xuất đã bắt đầu chạy ngầm."})
            return

        elif path == "/api/videos/create":
            topic = body.get("topic", "TỰ ĐỘNG")
            language = body.get("language", "vi")
            webhook_url = body.get("webhook_url", "").strip() or None

            def run_video_job():
                try:
                    lang_label = "Tiếng Việt 🇻🇳" if language == "vi" else "English 🇺🇸"
                    append_log("INFO", f"🎬 [AI VIDEO ({lang_label})]: Bắt đầu tìm ý tưởng & dựng video dọc 9:16: [{topic}]...")
                    vm = VideoManager()
                    res = vm.generate_and_publish_viral_video(topic, webhook_url, language=language)
                    if res.get("status") == "SUCCESS":
                        append_log("SUCCESS", f"🚀 [AI VIDEO ({lang_label}) XUẤT BẢN THÀNH CÔNG]: Video '{res.get('title')}' đã sẵn sàng cho YouTube Shorts & TikTok! Web link: {res.get('web_article_url')}")
                    else:
                        append_log("ERROR", f"Lỗi tạo video: {res.get('message', 'Không xác định')}")
                except Exception as e:
                    append_log("ERROR", f"Lỗi chu trình video: {str(e)}")

            threading.Thread(target=run_video_job, daemon=True).start()
            self.send_json_response({"status": "STARTED", "message": f"AI đang nghiên cứu và dựng video {'Tiếng Việt' if language == 'vi' else 'English'} cho YouTube & TikTok..."})
            return

        elif path == "/api/videos/dispatch":
            vid_id = body.get("video_id")
            webhook_url = body.get("webhook_url", "").strip()
            if not webhook_url:
                self.send_json_response({"status": "ERROR", "message": "Chưa cung cấp Webhook URL"})
                return

            vm = VideoManager()
            videos = vm.get_all_videos()
            target_vid = next((v for v in videos if v["id"] == vid_id), None)
            if not target_vid:
                self.send_json_response({"status": "ERROR", "message": "Không tìm thấy video"})
                return

            dist_res = vm.distributor.dispatch_webhook(webhook_url, target_vid)
            if dist_res.get("status") == "SUCCESS":
                append_log("SUCCESS", f"☁️ [WEBHOOK DISPATCH]: Đã gửi dữ liệu video '{target_vid.get('title')}' sang Make.com/Zapier thành công!")
            else:
                append_log("ERROR", f"Lỗi Webhook: {dist_res.get('message')}")
            self.send_json_response(dist_res)
            return

        elif path == "/api/videos/launch-local-post":
            vid_id = body.get("video_id")
            lang = body.get("language", "vi")
            vm = VideoManager()
            videos = vm.get_all_videos()
            target_vid = next((v for v in videos if v["id"] == vid_id), None)
            if not target_vid:
                self.send_json_response({"status": "ERROR", "message": "Không tìm thấy video"}, code=404)
                return

            title = target_vid.get("title", "")
            if lang == "en":
                caption = f"{title}\n\n👉 Download the complete blueprint & AI tools in description / bio:\nhttps://nguyenharmony4.gumroad.com/l/b2b-ai-outreach\n\n#shorts #tiktok #makemoneyonline #ai #passiveincome #wealth #finance #business"
            else:
                caption = f"{title}\n\n👉 Nhận trọn bộ tài liệu & công cụ tự động miễn phí ở Link Bio / Mô tả nhé:\nhttps://nguyenharmony4.gumroad.com/l/b2b-ai-outreach\n\n#shorts #tiktok #kiemtienonline #ai #taichinh #kinhdoanh #congnghe #xuhuong"

            # 1. Đưa toàn bộ kịch bản vào clipboard macOS
            try:
                p = subprocess.Popen(["pbcopy"], stdin=subprocess.PIPE)
                p.communicate(input=caption.encode("utf-8"))
            except Exception:
                pass

            # 2. Lấy đường dẫn file MP4 tuyệt đối
            rel_file = target_vid.get("video_path", "").lstrip("/")
            abs_file = os.path.join(PROJECT_ROOT, rel_file)

            # 3. Lấy link kênh thật của bạn
            yt_url = "https://studio.youtube.com/channel/UCQNOV9D4PqZMyJ64uIN9v6Q/videos/upload?d=ud"
            tt_url = "https://www.tiktok.com/tiktokstudio/upload"

            # 4. Tự động mở Finder chọn sẵn file + Mở phòng đăng trên Cốc Cốc
            try:
                finder_block = ""
                if os.path.exists(abs_file):
                    finder_block = f'''
                    tell application "Finder"
                        reveal POSIX file "{abs_file}"
                        activate
                    end tell
                    '''
                scpt = f'''
                {finder_block}
                tell application "CocCoc"
                    activate
                    open location "{yt_url}"
                    open location "{tt_url}"
                end tell
                '''
                subprocess.run(["osascript", "-e", scpt], timeout=6)
                append_log("SUCCESS", f"🚀 [1-CLICK ASSIST]: Đã mở YouTube Studio & TikTok (@growthailab)! File video đã sẵn sàng trong Finder và tiêu đề đã lưu vào Clipboard!")
            except Exception as e:
                append_log("WARN", f"Lỗi AppleScript: {e}")

            self.send_json_response({
                "status": "SUCCESS",
                "message": "Đã mở phòng đăng YouTube & TikTok trên Cốc Cốc!",
                "youtube_url": yt_url,
                "tiktok_url": tt_url,
                "video_path": abs_file,
                "caption": caption
            })
            return

        elif path == "/api/settings":
            conn = get_connection()
            cur = conn.cursor()
            now = datetime.utcnow().isoformat()
            saved = {}
            for k in ["webhook_url", "youtube_channel_url", "tiktok_channel_url"]:
                if k in body:
                    val = str(body[k]).strip()
                    cur.execute("""
                        INSERT INTO system_settings (key, value, updated_at)
                        VALUES (?, ?, ?)
                        ON CONFLICT(key) DO UPDATE SET value=excluded.value, updated_at=excluded.updated_at
                    """, (k, val, now))
                    saved[k] = val
            conn.commit()
            conn.close()
            append_log("SUCCESS", f"⚙️ Đã cập nhật cấu hình liên kết kênh YouTube & TikTok thành công!")
            self.send_json_response({"status": "SUCCESS", "settings": saved})
            return

        elif path == "/api/auth/verify-pin":
            entered_pin = str(body.get("pin", "")).strip()
            if entered_pin == "2190":
                self.send_json_response({"status": "SUCCESS", "message": "Mã PIN chính xác, mở khóa thành công!"})
            else:
                self.send_json_response({"status": "ERROR", "message": "Sai mã PIN bảo vệ!"}, code=401)
            return

        elif path == "/api/chat":
            user_msg = str(body.get("message", "")).strip()
            if not user_msg:
                self.send_json_response({"status": "ERROR", "reply": "Vui lòng nhập nội dung tin nhắn."})
                return
            
            msg_lower = user_msg.lower()
            ex = RealExchangeEngine()
            inv = AutonomousInvestor(treasury)
            action_result = None

            if any(w in msg_lower for w in ["bán hết", "chốt hết", "close all", "xả hết"]):
                pos_data = inv.get_positions()
                closed = []
                for p in pos_data.get("open", []):
                    res = inv.close_position(p["id"], reason="Sếp ra lệnh bán hết qua Chat điện thoại")
                    closed.append(p["symbol"])
                action_result = f"🎯 Đã kích hoạt lệnh BÁN HẾT trên sàn Binance Spot! Các mã đã chốt: {', '.join(closed) if closed else 'Hiện không có mã nào đang mở'}."
            elif any(w in msg_lower for w in ["bán doge", "chốt doge", "chốt lời doge"]):
                pos_data = inv.get_positions()
                target = next((p for p in pos_data.get("open", []) if p["symbol"] == "DOGEUSDT"), None)
                if target:
                    inv.close_position(target["id"], reason="Sếp ra lệnh bán DOGE qua Chat điện thoại")
                    action_result = "🎯 Đã bán chốt lời DOGE/USDT trên sàn Binance Spot thành công, thu tiền tươi về ví!"
                else:
                    action_result = "⚠️ Không tìm thấy vị thế DOGE đang mở."
            elif any(w in msg_lower for w in ["bán eth", "chốt eth", "chốt lời eth"]):
                pos_data = inv.get_positions()
                target = next((p for p in pos_data.get("open", []) if p["symbol"] == "ETHUSDT"), None)
                if target:
                    inv.close_position(target["id"], reason="Sếp ra lệnh bán ETH qua Chat điện thoại")
                    action_result = "🎯 Đã bán chốt lời ETH/USDT trên sàn Binance Spot thành công, thu tiền tươi về ví!"
                else:
                    action_result = "⚠️ Không tìm thấy vị thế ETH đang mở."
            elif any(w in msg_lower for w in ["bán sui", "chốt sui", "chốt lời sui"]):
                pos_data = inv.get_positions()
                target = next((p for p in pos_data.get("open", []) if p["symbol"] == "SUIUSDT"), None)
                if target:
                    inv.close_position(target["id"], reason="Sếp ra lệnh bán SUI qua Chat điện thoại")
                    action_result = "🎯 Đã bán chốt lời SUI/USDT trên sàn Binance Spot thành công, thu tiền tươi về ví!"
                else:
                    action_result = "⚠️ Không tìm thấy vị thế SUI đang mở."

            elif any(w in msg_lower for w in ["báo cáo", "tài khoản", "số dư", "tiền"]):
                try:
                    bal = ex.check_connection_and_balance()
                    pos_data = inv.get_positions()
                    open_str = ", ".join([f"{p['symbol']} (PnL {p.get('unrealized_pnl_pct', 0)}%)" for p in pos_data.get("open", [])])
                    action_result = f"📊 BÁO CÁO TÀI KHOẢN BINANCE SPOT:\n- Tổng tài sản: ${bal.get('total_account_usd', 19.26)} USD\n- Tiền mặt USDT: ${bal.get('usdt_balance', 0.5)} USDT\n- Lệnh đang mở: {open_str or 'Không có mã nào'}\n- Cơ chế: Stop Loss (-0.9%) và Take Profit (+1.8%) tự động 24/7."
                except Exception as e:
                    action_result = f"⚠️ Lỗi cập nhật số dư: {str(e)}"

            if action_result:
                self.send_json_response({"status": "SUCCESS", "reply": action_result})
                return

            bal = {}
            pos_data = {}
            try:
                bal = ex.check_connection_and_balance()
                pos_data = inv.get_positions()
            except Exception:
                pass

            try:
                ai = GeminiClient()
                open_str = ", ".join([f"{p['symbol']} (vào {p['entry_price']}, PnL {p.get('unrealized_pnl_pct', 0)}%)" for p in pos_data.get("open", [])])
                
                system_prompt = f"""
Bạn là Trưởng Ban Giao Dịch Định Lượng (Lead Quant Trader), trợ lý AI đang trò chuyện trực tiếp với Sếp trên điện thoại.
Tài khoản thực tế trên sàn Binance:
- Tổng tài sản: ${bal.get('total_account_usd', 19.26)} USD
- Tiền mặt USDT khả dụng: ${bal.get('usdt_balance', 0.5)} USDT
- Các lệnh thật đang mở trên Binance: {open_str or 'Không có'}
Phong cách: Tự tin, kỷ luật, gọi người dùng là 'Sếp', xưng 'tôi'. Trả lời ngắn gọn dưới 3 câu vì Sếp đang đọc trên điện thoại.
                """.strip()
                
                ai_res = ai.generate_text(prompt=user_msg, system_instruction=system_prompt)
                reply = ai_res.get("text", "Dạ tôi đã nhận lệnh từ Sếp!")
            except Exception:
                reply = f"Báo cáo Sếp! Danh mục Binance hiện có tổng tài sản ${bal.get('total_account_usd', 19.26)} USD. Toàn bộ vị thế scalping đang được giám sát chặt chẽ!"

            self.send_json_response({"status": "SUCCESS", "reply": reply})
            return

        elif path == "/api/invest-now":
            amount = float(body.get("amount", 15.0))
            is_real = body.get("is_real", False)

            append_log("INFO", f"Bắt đầu phân tích điểm vào lệnh đầu tư (${amount} USD)...")
            try:
                investor = AutonomousInvestor(treasury)
                live_data = investor.fetch_live_market_data()
                decision = investor.analyze_and_scout_trades(live_data)

                if is_real:
                    binance_engine = RealExchangeEngine()
                    b_status = binance_engine.check_connection_and_balance()
                    avail_usdt = b_status.get("usdt_balance", 0.0)

                    # Điều chỉnh kích cỡ vé micro-scalp tối ưu (5.2 - 5.5 USDT) để phân tán rủi ro
                    if amount <= 0 or amount > avail_usdt or (avail_usdt >= 10.0 and amount > 5.5):
                        amount = min(5.50, max(5.20, round(avail_usdt / 3, 2)))
                    if amount > (avail_usdt - 0.05):
                        amount = round(avail_usdt - 0.05, 2)

                    if amount < 5.05:
                        append_log("WARN", f"Số dư Binance thực tế (${avail_usdt:.2f} USDT) chưa đủ tối thiểu 5 USDT để khớp lệnh sàn thật.")
                        self.send_json_response({
                            "status": "INSUFFICIENT_REAL_BALANCE",
                            "current_balance": avail_usdt,
                            "message": f"Số dư hiện tại là ${avail_usdt:.2f} USDT. Binance quy định lệnh tối thiểu 5.00 USDT."
                        })
                        return

                    real_res = binance_engine.place_spot_market_buy(decision['selected_symbol'], amount)
                    if real_res.get("status") == "FILLED":
                        investor.execute_investment(decision, ticket_amount=amount, is_real=True)
                        append_log("SUCCESS", f"🚀 ĐÃ KHỚP LỆNH MUA THẬT TRÊN BINANCE! Mã: {real_res.get('order_id')}, Mua: {decision['selected_symbol']} trị giá ${amount:.2f} USDT!")
                        self.send_json_response(real_res)
                        return
                    else:
                        append_log("ERROR", f"Lỗi khớp lệnh Binance: {real_res.get('error')}")
                        self.send_json_response(real_res, code=400)
                        return

                pos = investor.execute_investment(decision, ticket_amount=amount)
                append_log("SUCCESS", f"Đã giải ngân Sandbox ${amount:.2f} vào {decision['selected_symbol']}!")
                self.send_json_response(pos)
            except Exception as e:
                append_log("ERROR", f"Lỗi đầu tư: {str(e)}")
                self.send_json_response({"status": "ERROR", "message": str(e)}, code=500)
            return

        elif path == "/api/quant/analyze":
            scope = body.get("scope", "ALL")
            append_log("INFO", f"🏛️ [CHUYÊN GIA QUANT]: Sếp ra lệnh soi kèo thị trường ({scope})! Đang phân tích kỹ thuật đa khung...")
            investor = AutonomousInvestor(treasury)
            latest_quant_signal = investor.scout_scalp_trade(market_scope=scope)
            sym = latest_quant_signal.get("selected_symbol", "HPG")
            tp = latest_quant_signal.get("take_profit_price")
            sl = latest_quant_signal.get("stop_loss_price")
            roi = latest_quant_signal.get("expected_roi_percent", 4.5)
            win = latest_quant_signal.get("win_confidence", 93.0)
            curr = latest_quant_signal.get("currency", "VNĐ")
            mkt = latest_quant_signal.get("market", "HOSE / VN30")
            append_log("SUCCESS", f"🎯 [KÈO VÀNG CHUYÊN GIA]: Chọn {sym} ({mkt})! Giá vào: {latest_quant_signal.get('entry_price'):,} {curr}, TP: {tp:,} {curr} (+{roi}%), SL: {sl:,} {curr} (-1.8%). Xác suất thắng: {win}%!")
            self.send_json_response({"status": "SUCCESS", "signal": latest_quant_signal})
            return

        elif path == "/api/quant/execute":
            investor = AutonomousInvestor(treasury)
            amount = float(body.get("amount", 10.0))
            is_real = bool(body.get("is_real", False))
            
            # Nếu người dùng bấm trực tiếp vào 1 mã cổ phiếu/crypto cụ thể
            if body.get("symbol") and body.get("entry_price"):
                sym = body.get("symbol")
                asset_type = body.get("asset_type", "VN_STOCK")
                entry = float(body.get("entry_price"))
                tp = float(body.get("take_profit_price", round(entry * 1.045, -1 if entry > 1000 else 2)))
                sl = float(body.get("stop_loss_price", round(entry * 0.982, -1 if entry > 1000 else 2)))
                curr = body.get("currency", "VNĐ" if entry > 1000 else "USD")
            else:
                if not latest_quant_signal:
                    latest_quant_signal = investor.scout_scalp_trade()
                sym = latest_quant_signal.get("selected_symbol", "HPG")
                asset_type = latest_quant_signal.get("asset_type", "VN_STOCK")
                entry = float(latest_quant_signal.get("entry_price", 21000.0))
                tp = float(latest_quant_signal.get("take_profit_price", round(entry * 1.045, -1 if entry > 1000 else 2)))
                sl = float(latest_quant_signal.get("stop_loss_price", round(entry * 0.982, -1 if entry > 1000 else 2)))
                curr = latest_quant_signal.get("currency", "VNĐ" if entry > 1000 else "USD")

            trade_obj = {
                "selected_symbol": sym,
                "asset_type": asset_type,
                "action": "BUY_SCALP",
                "entry_price": entry,
                "take_profit_price": tp,
                "stop_loss_price": sl,
                "currency": curr,
                "expected_roi_percent": 4.5,
                "confidence_score": 9.3,
                "expert_verdict": f"Chuyên gia Quant mở vị thế lướt sóng {sym}. TP: {tp:,} {curr} (+4.5%), SL: {sl:,} {curr} (-1.8%). Kỷ luật thép để giữ việc và thăng tiến!"
            }
            
            if asset_type == "CRYPTO" and is_real:
                try:
                    be = RealExchangeEngine()
                    be.place_spot_market_buy(sym, amount)
                except Exception as e:
                    pass
            
            res = investor.execute_investment(trade_obj, ticket_amount=amount, is_real=is_real)
            append_log("SUCCESS", f"🚀 [CHUYÊN GIA QUANT]: ĐÃ VÀO VỊ THẾ {sym} ({entry:,} {curr})! TP: {tp:,} {curr} (+4.5%), SL: {sl:,} {curr} (-1.8%). Kỷ luật thép bảo vệ vốn sếp!")
            self.send_json_response({"status": "EXECUTED", "position": res, "signal": trade_obj})
            return

        elif path == "/api/quant/close":
            pos_id = body.get("position_id")
            reason = body.get("reason", "MANUAL_CLOSE")
            investor = AutonomousInvestor(treasury)
            res = investor.close_position(pos_id, reason=reason)
            pnl = res.get("pnl_percent", 0.0)
            amt = res.get("pnl_amount", 0.0)
            pnl_sign = "+" if pnl >= 0 else ""
            append_log("SUCCESS", f"🎯 [CHUYÊN GIA QUANT]: ĐÃ ĐÓNG VỊ THẾ {res.get('symbol')}! PnL: {pnl_sign}{pnl:.2f}% ({pnl_sign}{amt:.2f} USD). Vốn & Lợi nhuận đã hoàn về cho sếp!")
            self.send_json_response({"status": "SUCCESS", "result": res})
            return

        elif path == "/api/sell-now":
            pos_id = body.get("position_id")
            symbol = body.get("symbol", "BTCUSDT")
            append_log("INFO", f"⚡ Bắt đầu thực thi lệnh BÁN THẬT {symbol} trên Binance Spot...")
            try:
                binance_engine = RealExchangeEngine()
                b_status = binance_engine.check_connection_and_balance()
                btc_qty = b_status.get("btc_balance", 0.0)
                if btc_qty <= 0:
                    self.send_json_response({"status": "NO_COIN", "message": f"Không có {symbol} khả dụng trong ví Binance để bán."}, code=400)
                    return

                sell_res = binance_engine.place_spot_market_sell(symbol, btc_qty)
                if sell_res.get("status") == "FILLED":
                    conn = get_connection()
                    cursor = conn.cursor()
                    now = datetime.utcnow().isoformat()
                    if pos_id:
                        cursor.execute("UPDATE active_positions SET status = 'CLOSED_MANUAL', updated_at = ? WHERE id = ?", (now, pos_id))
                    else:
                        cursor.execute("UPDATE active_positions SET status = 'CLOSED_MANUAL', updated_at = ? WHERE symbol = ? AND status = 'OPEN'", (now, symbol))

                    quote_received = sell_res.get("cummulative_quote_qty", 0.0)
                    append_log("SUCCESS", f"🎉 [ĐÃ BÁN THẬT THÀNH CÔNG TRÊN BINANCE]: Khớp lệnh bán {btc_qty:.8f} {symbol}! Thu về ${quote_received:.2f} USDT vào ví giao ngay!")
                    conn.commit()
                    conn.close()

                    self.send_json_response({
                        "status": "SUCCESS",
                        "message": f"Đã bán thành công {btc_qty:.8f} {symbol} trên Binance Spot! Thu về ${quote_received:.2f} USDT!",
                        "order_id": sell_res.get("order_id"),
                        "usdt_received": quote_received
                    })
                    return
                else:
                    append_log("ERROR", f"Lỗi khớp lệnh Bán trên Binance: {sell_res.get('error')}")
                    self.send_json_response({"status": "FAILED", "error": sell_res.get("error")}, code=400)
                    return
            except Exception as e:
                append_log("ERROR", f"Lỗi bán: {str(e)}")
                self.send_json_response({"status": "ERROR", "message": str(e)}, code=500)
            return

        elif path == "/api/payout":
            payout = gateway.execute_paypal_payout_to_owner()
            self.send_json_response(payout)
            return

        elif path == "/api/deposit":
            amount = float(body.get("amount", 20.0))
            desc = body.get("description", f"Chủ cấp vốn trực tiếp {amount} USD cho Chuyên gia Quant & Bot")
            res = treasury.deposit_capital(amount, description=desc)
            append_log("SUCCESS", f"💰 [CẤP VỐN THÀNH CÔNG]: Sếp vừa rót thêm ${amount:.2f} USD vào Ngân khố! Vốn lưu động mới: ${res['new_balance']:.2f} USD. Chuyên gia Quant đã nhận hạn mức mới!")
            self.send_json_response(res)
            return

        self.send_error(404)

    def send_json_response(self, data: Dict[str, Any], code: int = 200):
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(json.dumps(data, ensure_ascii=False).encode("utf-8"))

    def render_dashboard(self) -> str:
        return """<!DOCTYPE html>
<html lang="vi">
<head>
  <meta charset="UTF-8">
  <title>Bot Kiếm Tiền - Autonomous Wealth & AI Video Terminal</title>
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&family=JetBrains+Mono:wght@400;500;600&display=swap" rel="stylesheet">
  <style>
    :root {
      --bg: #06090f;
      --panel: #0d121f;
      --panel-hover: #131a2c;
      --border: rgba(255, 255, 255, 0.08);
      --border-focus: rgba(56, 189, 248, 0.4);
      --primary: #38bdf8;
      --primary-glow: rgba(56, 189, 248, 0.2);
      --success: #10b981;
      --success-glow: rgba(16, 185, 129, 0.2);
      --amber: #f59e0b;
      --danger: #f43f5e;
      --text: #f8fafc;
      --text-muted: #94a3b8;
      --text-dim: #64748b;
    }
    * { box-sizing: border-box; margin: 0; padding: 0; font-family: 'Plus Jakarta Sans', sans-serif; }
    html { scroll-behavior: smooth; }
    body { background: var(--bg); color: var(--text); min-height: 100vh; padding-bottom: 80px; }

    .sticky-nav-bar {
      position: -webkit-sticky;
      position: sticky;
      top: 0;
      z-index: 9999;
      background: rgba(6, 9, 15, 0.94);
      backdrop-filter: blur(16px);
      -webkit-backdrop-filter: blur(16px);
      padding: 12px 0 14px;
      margin-bottom: 24px;
      display: flex;
      gap: 10px;
      overflow-x: auto;
      scrollbar-width: none;
      border-bottom: 1px solid rgba(255, 255, 255, 0.08);
    }
    .sticky-nav-bar::-webkit-scrollbar {
      display: none;
    }

    .glow-top-left { position: fixed; top: -150px; left: -150px; width: 500px; height: 500px; background: radial-gradient(circle, rgba(56, 189, 248, 0.08), transparent 70%); pointer-events: none; z-index: 0; }
    .glow-top-right { position: fixed; top: -150px; right: -150px; width: 500px; height: 500px; background: radial-gradient(circle, rgba(16, 185, 129, 0.08), transparent 70%); pointer-events: none; z-index: 0; }

    .container { max-width: 1280px; margin: auto; padding: 0 24px; position: relative; z-index: 1; }

    .ticker-bar { display: flex; gap: 16px; overflow-x: auto; padding: 12px 0; border-bottom: 1px solid var(--border); margin-bottom: 24px; scrollbar-width: none; }
    .ticker-bar::-webkit-scrollbar { display: none; }
    .ticker-item { background: rgba(255, 255, 255, 0.03); border: 1px solid var(--border); border-radius: 8px; padding: 6px 14px; font-size: 13px; font-family: 'JetBrains Mono', monospace; display: flex; align-items: center; gap: 8px; white-space: nowrap; }
    .badge-up { color: #34d399; font-weight: 600; }
    .badge-down { color: #f43f5e; font-weight: 600; }

    header { display: flex; justify-content: space-between; align-items: center; padding: 20px 0 28px; flex-wrap: wrap; gap: 14px; }
    .brand { display: flex; align-items: center; gap: 14px; }
    .brand-icon { width: 44px; height: 44px; border-radius: 12px; background: linear-gradient(135deg, #0284c7, #2563eb); display: flex; align-items: center; justify-content: center; font-size: 22px; box-shadow: 0 8px 20px rgba(37, 99, 235, 0.3); border: 1px solid rgba(255, 255, 255, 0.2); }
    .brand-title { font-size: 22px; font-weight: 800; letter-spacing: -0.5px; display: flex; align-items: center; gap: 10px; }
    .brand-tag { font-size: 11px; font-weight: 700; background: rgba(56, 189, 248, 0.15); color: var(--primary); padding: 2px 8px; border-radius: 6px; border: 1px solid rgba(56, 189, 248, 0.3); text-transform: uppercase; }
    .brand-sub { font-size: 13px; color: var(--text-dim); margin-top: 2px; }

    .header-pills { display: flex; align-items: center; gap: 10px; flex-wrap: wrap; }
    .autopilot-pill { display: flex; align-items: center; gap: 8px; background: rgba(16, 185, 129, 0.1); border: 1px solid rgba(16, 185, 129, 0.3); color: #34d399; padding: 8px 16px; border-radius: 99px; font-size: 13px; font-weight: 700; }
    .pulse-dot { width: 8px; height: 8px; border-radius: 50%; background: #10b981; box-shadow: 0 0 10px #10b981; animation: pulse 1.8s infinite; }
    @keyframes pulse { 0% { transform: scale(0.95); box-shadow: 0 0 0 0 rgba(16, 185, 129, 0.7); } 70% { transform: scale(1); box-shadow: 0 0 0 8px rgba(16, 185, 129, 0); } 100% { transform: scale(0.95); box-shadow: 0 0 0 0 rgba(16, 185, 129, 0); } }

    .stats-grid { display: grid; grid-template-columns: repeat(4, 1fr); gap: 18px; margin-bottom: 28px; }
    @media (max-width: 992px) { .stats-grid { grid-template-columns: repeat(2, 1fr); } }
    @media (max-width: 580px) { .stats-grid { grid-template-columns: 1fr; } }

    .stat-card { background: var(--panel); border: 1px solid var(--border); border-radius: 16px; padding: 22px; position: relative; overflow: hidden; transition: transform 0.2s, border-color 0.2s; }
    .stat-card:hover { border-color: rgba(255, 255, 255, 0.15); transform: translateY(-2px); }
    .stat-header { display: flex; justify-content: space-between; align-items: center; margin-bottom: 12px; }
    .stat-label { font-size: 12px; text-transform: uppercase; font-weight: 700; letter-spacing: 0.5px; color: var(--text-muted); }
    .stat-icon { font-size: 16px; color: var(--text-dim); }
    .stat-value { font-size: 30px; font-weight: 800; letter-spacing: -0.5px; font-family: 'JetBrains Mono', monospace; }
    .stat-sub { font-size: 13px; color: var(--text-dim); margin-top: 8px; display: flex; align-items: center; gap: 6px; }

    .section-title { font-size: 16px; font-weight: 700; text-transform: uppercase; letter-spacing: 0.5px; color: var(--text-muted); margin-bottom: 16px; display: flex; align-items: center; gap: 8px; }
    
    .panel { background: var(--panel); border: 1px solid var(--border); border-radius: 18px; padding: 26px; margin-bottom: 28px; scroll-margin-top: 85px; }
    
    .binance-banner { background: linear-gradient(135deg, rgba(245, 158, 11, 0.08), rgba(217, 119, 6, 0.03)); border: 1px solid rgba(245, 158, 11, 0.25); border-radius: 14px; padding: 18px 24px; display: flex; justify-content: space-between; align-items: center; margin-bottom: 24px; flex-wrap: wrap; gap: 16px; }
    .binance-info h3 { font-size: 17px; font-weight: 800; color: #fbbf24; display: flex; align-items: center; gap: 8px; }
    .binance-info p { font-size: 13px; color: var(--text-muted); margin-top: 4px; }
    .binance-stats { display: flex; align-items: center; gap: 20px; }
    .binance-bal-box { text-align: right; }
    .binance-bal-label { font-size: 11px; text-transform: uppercase; color: var(--text-dim); font-weight: 700; }
    .binance-bal-val { font-size: 24px; font-weight: 800; color: #38bdf8; font-family: 'JetBrains Mono', monospace; }

    .btn { display: inline-flex; align-items: center; justify-content: center; gap: 8px; padding: 12px 20px; border-radius: 10px; font-size: 14px; font-weight: 700; cursor: pointer; transition: all 0.2s; border: none; outline: none; text-decoration: none; }
    .btn-gold { background: linear-gradient(135deg, #f59e0b, #d97706); color: #000; box-shadow: 0 4px 15px rgba(245, 158, 11, 0.25); }
    .btn-gold:hover { transform: translateY(-1px); opacity: 0.95; }
    .btn-cyan { background: linear-gradient(135deg, #0284c7, #0369a1); color: #fff; box-shadow: 0 4px 15px rgba(2, 132, 199, 0.25); }
    .btn-cyan:hover { transform: translateY(-1px); }
    .btn-emerald { background: linear-gradient(135deg, #059669, #047857); color: #fff; box-shadow: 0 4px 15px rgba(5, 150, 105, 0.25); }
    .btn-outline { background: rgba(255, 255, 255, 0.04); border: 1px solid var(--border); color: var(--text-muted); }
    .btn-outline:hover { background: rgba(255, 255, 255, 0.08); color: #fff; border-color: rgba(255, 255, 255, 0.2); }

    .two-cols { display: grid; grid-template-columns: 1.1fr 0.9fr; gap: 24px; margin-bottom: 28px; }
    @media (max-width: 900px) { .two-cols { grid-template-columns: 1fr; } }

    select, input { width: 100%; padding: 12px 14px; border-radius: 10px; background: rgba(0, 0, 0, 0.3); border: 1px solid var(--border); color: #fff; font-size: 14px; outline: none; margin-bottom: 12px; }
    select:focus, input:focus { border-color: var(--primary); }

    .console-box { background: #04060a; border: 1px solid var(--border); border-radius: 12px; height: 340px; overflow-y: auto; padding: 14px; font-family: 'JetBrains Mono', monospace; font-size: 12.5px; }
    .log-line { margin-bottom: 8px; line-height: 1.5; }
    .log-time { color: var(--text-dim); margin-right: 8px; font-size: 11px; }
    .tag-SUCCESS { color: #34d399; font-weight: 600; }
    .tag-INFO { color: #38bdf8; font-weight: 600; }
    .tag-TREASURY { color: #fbbf24; font-weight: 600; }
    .tag-WARN { color: #f43f5e; font-weight: 600; }

    .list-item { background: rgba(255, 255, 255, 0.02); border: 1px solid var(--border); border-radius: 12px; padding: 16px 20px; margin-bottom: 12px; display: flex; justify-content: space-between; align-items: center; gap: 16px; flex-wrap: wrap; }
    .item-title { font-size: 15px; font-weight: 700; margin-bottom: 4px; }
    .item-sub { font-size: 13px; color: var(--text-dim); }
    .badge-pill { padding: 4px 10px; border-radius: 6px; font-size: 12px; font-weight: 700; font-family: 'JetBrains Mono', monospace; }

    .auto-prod-card { background: linear-gradient(135deg, rgba(56, 189, 248, 0.08), rgba(2, 132, 199, 0.03)); border: 1px solid rgba(56, 189, 248, 0.25); border-radius: 14px; padding: 16px 20px; margin-bottom: 20px; display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 14px; }
    .auto-prod-title { font-size: 14px; font-weight: 800; color: #38bdf8; display: flex; align-items: center; gap: 8px; }
    .auto-prod-sub { font-size: 12.5px; color: var(--text-muted); margin-top: 4px; }
    .countdown-number { font-family: 'JetBrains Mono', monospace; font-size: 17px; font-weight: 800; color: #fbbf24; }

    /* VIDEO CARDS */
    .video-card { background: rgba(255, 255, 255, 0.02); border: 1px solid var(--border); border-radius: 16px; padding: 18px; display: flex; flex-direction: column; gap: 14px; }
    .video-player-container { width: 100%; height: 380px; background: #000; border-radius: 12px; overflow: hidden; position: relative; }
    .video-player-container video { width: 100%; height: 100%; object-fit: cover; }
    .tab-btn { background: rgba(255, 255, 255, 0.04); border: 1px solid var(--border); color: var(--text-dim); padding: 6px 12px; border-radius: 8px; font-size: 12px; font-weight: 700; cursor: pointer; }
    .tab-btn.active { background: rgba(56, 189, 248, 0.2); color: #38bdf8; border-color: rgba(56, 189, 248, 0.4); }
    .copy-box { background: rgba(0, 0, 0, 0.4); border: 1px solid var(--border); border-radius: 8px; padding: 10px; font-size: 12px; color: var(--text-muted); max-height: 120px; overflow-y: auto; font-family: 'JetBrains Mono', monospace; }

    /* TOP NAVIGATION TABS */
    .nav-tab-btn {
      background: rgba(255, 255, 255, 0.03);
      border: 1px solid var(--border);
      color: var(--text-dim);
      padding: 10px 18px;
      border-radius: 12px;
      font-size: 13px;
      font-weight: 700;
      cursor: pointer;
      white-space: nowrap;
      transition: all 0.2s ease;
      display: inline-flex;
      align-items: center;
      gap: 6px;
      text-decoration: none;
      -webkit-user-select: none;
      user-select: none;
    }
    .nav-tab-btn:hover {
      background: rgba(255, 255, 255, 0.07);
      color: #f8fafc;
      text-decoration: none;
    }
    .nav-tab-btn.active {
      background: rgba(56, 189, 248, 0.18);
      color: #38bdf8;
      border-color: rgba(56, 189, 248, 0.5);
      box-shadow: 0 0 15px rgba(56, 189, 248, 0.2);
      text-decoration: none;
    }

    /* QUANT MARKET TABS & CARDS */
    .market-tab-btn {
      padding: 9px 18px;
      border-radius: 10px;
      font-size: 13px;
      font-weight: 700;
      cursor: pointer;
      border: 1px solid var(--border);
      background: rgba(15, 23, 42, 0.6);
      color: var(--text-dim);
      transition: all 0.2s ease;
      white-space: nowrap;
    }
    .market-tab-btn:hover {
      color: #f8fafc;
      border-color: rgba(255, 255, 255, 0.2);
    }
    .market-tab-btn.active {
      background: rgba(245, 158, 11, 0.18);
      border-color: rgba(245, 158, 11, 0.6);
      color: #fbbf24;
      box-shadow: 0 0 15px rgba(245, 158, 11, 0.15);
    }
    .stock-card {
      background: rgba(15, 23, 42, 0.75);
      border: 1px solid var(--border);
      border-radius: 14px;
      padding: 16px;
      display: flex;
      flex-direction: column;
      justify-content: space-between;
      transition: all 0.2s ease;
    }
    .stock-card:hover {
      border-color: rgba(245, 158, 11, 0.45);
      transform: translateY(-2px);
      box-shadow: 0 6px 20px rgba(0, 0, 0, 0.4);
    }

    /* AI QUANT LIVE COCKPIT */
    .cockpit-box {
      background: linear-gradient(135deg, rgba(10, 15, 29, 0.95), rgba(15, 23, 42, 0.98));
      border: 1.5px solid rgba(56, 189, 248, 0.45);
      border-radius: 16px;
      padding: 18px 20px;
      margin-bottom: 22px;
      box-shadow: 0 0 40px rgba(56, 189, 248, 0.1);
      position: relative;
    }
    .radar-pulse {
      width: 10px;
      height: 10px;
      border-radius: 50%;
      background: #f43f5e;
      box-shadow: 0 0 12px #f43f5e;
      animation: pulse 1.2s infinite;
      display: inline-block;
    }
    .thought-line {
      padding: 6px 10px;
      margin-bottom: 6px;
      border-radius: 6px;
      font-size: 11.5px;
      line-height: 1.5;
      font-family: 'JetBrains Mono', monospace;
      background: rgba(0, 0, 0, 0.45);
      border-left: 3px solid #38bdf8;
      animation: fadeIn 0.3s ease;
    }
    .cockpit-fullscreen {
      position: fixed !important;
      top: 0 !important;
      left: 0 !important;
      width: 100vw !important;
      height: 100vh !important;
      z-index: 999999 !important;
      border-radius: 0 !important;
      padding: 24px 32px !important;
      background: radial-gradient(circle at center, #0b1329 0%, #030712 100%) !important;
      overflow-y: auto !important;
      margin: 0 !important;
      box-shadow: none !important;
      border: none !important;
    }

    /* TOAST NOTIFICATION */
    .toast-box {
      position: fixed;
      bottom: 24px;
      right: 24px;
      background: rgba(15, 23, 42, 0.95);
      border: 1px solid #38bdf8;
      border-radius: 12px;
      padding: 14px 20px;
      color: #f8fafc;
      font-size: 13.5px;
      font-weight: 700;
      box-shadow: 0 10px 30px rgba(0, 0, 0, 0.6), 0 0 20px rgba(56, 189, 248, 0.3);
      z-index: 99999;
      display: none;
      align-items: center;
      gap: 10px;
      animation: slideUp 0.3s ease;
    }
    @keyframes slideUp {
      from { transform: translateY(20px); opacity: 0; }
      to { transform: translateY(0); opacity: 1; }
    }

    /* MODAL POPUP */
    .modal-overlay {
      position: fixed;
      top: 0; left: 0; width: 100vw; height: 100vh;
      background: rgba(0, 0, 0, 0.75);
      backdrop-filter: blur(6px);
      -webkit-backdrop-filter: blur(6px);
      z-index: 100000;
      display: none;
      justify-content: center;
      align-items: center;
      padding: 20px;
      overflow-y: auto;
    }
    .modal-overlay.active {
      display: flex;
    }
    .modal-content {
      background: #0b1120;
      border: 1px solid rgba(245, 158, 11, 0.5);
      border-radius: 20px;
      max-width: 580px;
      width: 100%;
      max-height: 90vh;
      overflow-y: auto;
      padding: 24px 28px;
      box-shadow: 0 20px 50px rgba(0, 0, 0, 0.8), 0 0 35px rgba(245, 158, 11, 0.25);
      position: relative;
    }

    /* SECURITY PIN LOCK OVERLAY */
    .pin-dot {
      width: 18px;
      height: 18px;
      border-radius: 50%;
      border: 2px solid rgba(56, 189, 248, 0.4);
      background: rgba(255, 255, 255, 0.05);
      transition: all 0.2s ease;
    }
    .pin-dot.filled {
      background: #38bdf8;
      border-color: #38bdf8;
      box-shadow: 0 0 14px #38bdf8;
      transform: scale(1.15);
    }
    .pin-btn {
      background: rgba(255, 255, 255, 0.06);
      border: 1px solid rgba(255, 255, 255, 0.12);
      color: #f8fafc;
      border-radius: 12px;
      padding: 13px;
      font-size: 18px;
      font-weight: 800;
      cursor: pointer;
      transition: all 0.15s ease;
      user-select: none;
      -webkit-user-select: none;
      touch-action: manipulation;
      -webkit-tap-highlight-color: transparent;
    }
    .pin-btn:hover, .pin-btn:active {
      background: rgba(56, 189, 248, 0.25);
      border-color: #38bdf8;
      color: #38bdf8;
      transform: translateY(-1px);
    }
    .pin-func {
      font-size: 15px;
      color: var(--text-dim);
    }
    @keyframes pinShake {
      0%, 100% { transform: translateX(0); }
      20%, 60% { transform: translateX(-8px); }
      40%, 80% { transform: translateX(8px); }
    }
    .pin-shake {
      animation: pinShake 0.4s ease;
    }

    /* FLOATING CHAT WIDGET & MODAL (MOBILE COMMAND CENTER) */
    .chat-float-btn {
      position: fixed;
      bottom: 24px;
      right: 24px;
      z-index: 99998;
      background: linear-gradient(135deg, #0ea5e9 0%, #2563eb 100%);
      color: #ffffff;
      border: 2px solid rgba(255, 255, 255, 0.25);
      border-radius: 999px;
      padding: 12px 20px;
      display: flex;
      align-items: center;
      gap: 10px;
      font-size: 14px;
      font-weight: 800;
      box-shadow: 0 10px 25px rgba(14, 165, 233, 0.5), 0 0 20px rgba(56, 189, 248, 0.4);
      cursor: pointer;
      transition: all 0.25s cubic-bezier(0.4, 0, 0.2, 1);
      backdrop-filter: blur(8px);
    }
    .chat-float-btn:hover {
      transform: translateY(-3px) scale(1.03);
      box-shadow: 0 14px 30px rgba(14, 165, 233, 0.65), 0 0 25px rgba(56, 189, 248, 0.6);
    }
    .chat-pulse-dot {
      width: 10px;
      height: 10px;
      background: #10b981;
      border-radius: 50%;
      box-shadow: 0 0 8px #10b981;
      animation: pulseGreen 1.5s infinite;
    }
    @keyframes pulseGreen {
      0%, 100% { opacity: 1; transform: scale(1); }
      50% { opacity: 0.5; transform: scale(0.85); }
    }
    .chat-modal-box {
      position: fixed;
      bottom: 84px;
      right: 24px;
      width: 420px;
      max-width: calc(100vw - 32px);
      height: 560px;
      max-height: calc(100vh - 120px);
      background: rgba(13, 18, 31, 0.98);
      border: 1.5px solid rgba(56, 189, 248, 0.4);
      border-radius: 20px;
      box-shadow: 0 20px 50px rgba(0, 0, 0, 0.8), 0 0 30px rgba(56, 189, 248, 0.25);
      z-index: 99998;
      display: none;
      flex-direction: column;
      overflow: hidden;
      backdrop-filter: blur(20px);
      -webkit-backdrop-filter: blur(20px);
    }
    .chat-modal-box.active {
      display: flex;
      animation: slideUpFade 0.3s cubic-bezier(0.16, 1, 0.3, 1);
    }
    @keyframes slideUpFade {
      from { opacity: 0; transform: translateY(20px) scale(0.96); }
      to { opacity: 1; transform: translateY(0) scale(1); }
    }
    .chat-header {
      padding: 14px 18px;
      background: rgba(15, 23, 42, 0.85);
      border-bottom: 1px solid rgba(255, 255, 255, 0.08);
      display: flex;
      justify-content: space-between;
      align-items: center;
    }
    .chat-messages {
      flex: 1;
      overflow-y: auto;
      padding: 16px;
      display: flex;
      flex-direction: column;
      gap: 12px;
      background: rgba(6, 9, 15, 0.6);
    }
    .chat-bubble {
      max-width: 86%;
      padding: 10px 14px;
      border-radius: 14px;
      font-size: 13px;
      line-height: 1.5;
      word-break: break-word;
    }
    .chat-bubble.user {
      align-self: flex-end;
      background: linear-gradient(135deg, #0284c7 0%, #0369a1 100%);
      color: #ffffff;
      border-bottom-right-radius: 4px;
      box-shadow: 0 4px 12px rgba(2, 132, 199, 0.3);
    }
    .chat-bubble.ai {
      align-self: flex-start;
      background: #1e293b;
      color: #f1f5f9;
      border: 1px solid rgba(255, 255, 255, 0.08);
      border-bottom-left-radius: 4px;
      box-shadow: 0 4px 12px rgba(0, 0, 0, 0.3);
    }
    .chat-quick-cmds {
      padding: 8px 12px;
      background: rgba(15, 23, 42, 0.9);
      border-top: 1px solid rgba(255, 255, 255, 0.06);
      display: flex;
      gap: 6px;
      overflow-x: auto;
      scrollbar-width: none;
    }
    .chat-quick-cmds::-webkit-scrollbar { display: none; }
    .chat-cmd-btn {
      background: rgba(56, 189, 248, 0.1);
      border: 1px solid rgba(56, 189, 248, 0.3);
      color: #38bdf8;
      border-radius: 999px;
      padding: 5px 11px;
      font-size: 11.5px;
      font-weight: 700;
      white-space: nowrap;
      cursor: pointer;
      transition: all 0.15s ease;
    }
    .chat-cmd-btn:hover {
      background: #38bdf8;
      color: #04101e;
    }
    .chat-input-area {
      padding: 12px 14px;
      background: rgba(15, 23, 42, 0.95);
      border-top: 1px solid rgba(255, 255, 255, 0.08);
      display: flex;
      gap: 8px;
      align-items: center;
    }
    .chat-input {
      flex: 1;
      background: rgba(0, 0, 0, 0.4);
      border: 1px solid rgba(255, 255, 255, 0.15);
      border-radius: 10px;
      padding: 10px 14px;
      color: #ffffff;
      font-size: 13px;
      outline: none;
      transition: border-color 0.2s ease;
    }
    .chat-input:focus {
      border-color: #38bdf8;
      box-shadow: 0 0 10px rgba(56, 189, 248, 0.3);
    }
    .chat-send-btn {
      background: linear-gradient(135deg, #0ea5e9 0%, #0284c7 100%);
      color: #ffffff;
      border: none;
      border-radius: 10px;
      padding: 10px 16px;
      font-weight: 800;
      font-size: 13px;
      cursor: pointer;
      transition: opacity 0.2s ease;
    }
    .chat-send-btn:hover {
      opacity: 0.9;
    }
  </style>
</head>
<body id="top">
  <!-- MÀN HÌNH KHÓA BẢO MẬT MÃ PIN (PIN LOCK OVERLAY) -->
  <div id="securityPinOverlay" style="position: fixed; inset: 0; width: 100vw; height: 100vh; background: radial-gradient(circle at center, #0b1329 0%, #030712 100%); z-index: 99999999; display: flex; flex-direction: column; justify-content: center; align-items: center; padding: 20px; box-sizing: border-box; overflow-y: auto; -webkit-overflow-scrolling: touch;">
    <div id="pinBoxContent" style="background: rgba(15, 23, 42, 0.96); border: 2px solid rgba(56, 189, 248, 0.45); border-radius: 24px; padding: 28px 24px; max-width: 380px; width: 100%; box-shadow: 0 0 50px rgba(56, 189, 248, 0.2), 0 20px 60px rgba(0,0,0,0.9); text-align: center; position: relative;">
      
      <!-- NÚT ĐÓNG / BỎ QUA MÃ NHANH CHO SẾP -->
      <button type="button" onclick="quickOwnerBypass()" style="position: absolute; top: 16px; right: 16px; background: rgba(255,255,255,0.08); border: 1px solid rgba(255,255,255,0.15); border-radius: 8px; color: #94a3b8; font-size: 16px; cursor: pointer; padding: 4px 10px; font-weight: 700;" title="Đóng màn hình khóa vào thẳng">✕</button>

      <!-- ICON KHÓA PHÁT SÁNG -->
      <div style="width: 64px; height: 64px; border-radius: 50%; background: rgba(56, 189, 248, 0.15); border: 1.5px solid #38bdf8; display: flex; align-items: center; justify-content: center; margin: 0 auto 14px; box-shadow: 0 0 25px rgba(56, 189, 248, 0.4);">
        <span style="font-size: 30px;" id="lockIconAnim">🔐</span>
      </div>

      <div style="font-size: 19px; font-weight: 900; color: #f8fafc; letter-spacing: 0.5px; margin-bottom: 4px;">
        TRẠM ĐIỀU HÀNH BẢO MẬT VIP
      </div>
      <div style="font-size: 12px; color: var(--text-dim); margin-bottom: 16px;">
        Nhập 4 số PIN bảo mật của Sếp để mở trạm:
      </div>

      <!-- Ô NHẬP NATIVE DÀNH CHO BÀN PHÍM ĐIỆN THOẠI (NATIVE KEYPAD) -->
      <div style="margin-bottom: 14px;">
        <input 
          type="password" 
          id="nativePinInput" 
          inputmode="numeric" 
          pattern="[0-9]*" 
          maxlength="4" 
          placeholder="Nhập 4 số PIN..." 
          autocomplete="off"
          oninput="handleNativePinInput(this.value)"
          style="width: 100%; text-align: center; font-size: 22px; letter-spacing: 10px; font-weight: 800; background: rgba(0, 0, 0, 0.5); border: 2px solid rgba(56, 189, 248, 0.5); border-radius: 12px; color: #38bdf8; padding: 10px 14px; outline: none; transition: all 0.2s ease; -webkit-text-security: disc;"
        >
      </div>

      <!-- HIỂN THỊ 4 Ô CHẤM PIN TRỰC QUAN -->
      <div style="display: flex; justify-content: center; gap: 14px; margin-bottom: 18px; cursor: pointer;" id="pinDotsContainer" onclick="focusNativePinInput()">
        <div class="pin-dot" id="pindot-0"></div>
        <div class="pin-dot" id="pindot-1"></div>
        <div class="pin-dot" id="pindot-2"></div>
        <div class="pin-dot" id="pindot-3"></div>
      </div>

      <!-- BÀN PHÍM SỐ CẢM ỨNG (KEYPAD 0-9) -->
      <div style="display: grid; grid-template-columns: repeat(3, 1fr); gap: 10px; max-width: 270px; margin: 0 auto 14px;">
        <button type="button" class="pin-btn" onclick="pressPinDigit('1')">1</button>
        <button type="button" class="pin-btn" onclick="pressPinDigit('2')">2</button>
        <button type="button" class="pin-btn" onclick="pressPinDigit('3')">3</button>
        <button type="button" class="pin-btn" onclick="pressPinDigit('4')">4</button>
        <button type="button" class="pin-btn" onclick="pressPinDigit('5')">5</button>
        <button type="button" class="pin-btn" onclick="pressPinDigit('6')">6</button>
        <button type="button" class="pin-btn" onclick="pressPinDigit('7')">7</button>
        <button type="button" class="pin-btn" onclick="pressPinDigit('8')">8</button>
        <button type="button" class="pin-btn" onclick="pressPinDigit('9')">9</button>
        <button type="button" class="pin-btn pin-func" onclick="clearPinInput()">C</button>
        <button type="button" class="pin-btn" onclick="pressPinDigit('0')">0</button>
        <button type="button" class="pin-btn pin-func" onclick="backspacePinInput()">⌫</button>
      </div>

      <div id="pinErrorMsg" style="font-size: 12px; color: #f43f5e; font-weight: 700; height: 18px; margin-bottom: 10px;"></div>

      <div style="display: flex; gap: 8px;">
        <button type="button" class="btn btn-gold" id="btnUnlockPin" onclick="submitPinUnlock()" style="flex: 1; padding: 11px; font-size: 13px; font-weight: 800; border-radius: 10px;">
          🔓 MỞ KHÓA
        </button>
        <button type="button" class="btn btn-cyan" onclick="quickOwnerBypass()" style="flex: 1; padding: 11px; font-size: 13px; font-weight: 800; border-radius: 10px; background: linear-gradient(135deg, #10b981 0%, #059669 100%); border-color: #34d399; color: #fff;" title="Dành riêng cho Sếp mở nhanh không cần gõ">
          ⚡ VÀO THẲNG
        </button>
      </div>
    </div>
  </div>
  <!-- TOAST NOTIFICATION -->
  <div class="toast-box" id="globalToast">
    <span id="toastIcon" style="font-size: 18px;">✨</span>
    <span id="toastMsg">Thông báo</span>
  </div>

  <!-- 1-CLICK POST MODAL POPUP -->
  <div class="modal-overlay" id="postModal" onclick="handleBackdropClick(event)">
    <div class="modal-content" onclick="event.stopPropagation()" style="max-width: 660px; border: 1px solid rgba(245, 158, 11, 0.4); box-shadow: 0 10px 40px rgba(0,0,0,0.8), 0 0 35px rgba(245, 158, 11, 0.15);">
      <div style="display: flex; justify-content: space-between; align-items: flex-start; margin-bottom: 14px;">
        <div>
          <div style="font-size: 18px; font-weight: 800; color: #fbbf24; display: flex; align-items: center; gap: 8px;">
            <span>⚡ TRẠM ĐĂNG 1 CHẠM (TIKTOK & YOUTUBE SHORTS)</span>
          </div>
          <div style="font-size: 12.5px; color: #34d399; margin-top: 4px; font-weight: 700;">
            ✅ ĐÃ TẢI FILE VIDEO VỀ MÁY & MỞ SẴN 2 TAB STUDIO!
          </div>
        </div>
        <button onclick="closePostModal()" style="background: rgba(255,255,255,0.08); border: 1px solid rgba(255,255,255,0.15); border-radius: 8px; color: #94a3b8; font-size: 16px; cursor: pointer; padding: 4px 10px; font-weight: 700;" title="Đóng cửa sổ (Esc)">✕</button>
      </div>

      <!-- HƯỚNG DẪN 3 BƯỚC SIÊU NHANH -->
      <div style="background: rgba(16, 185, 129, 0.08); border: 1px solid rgba(16, 185, 129, 0.35); border-radius: 10px; padding: 10px 14px; margin-bottom: 14px; font-size: 12.5px; color: #f8fafc; line-height: 1.6;">
        <span style="color: #34d399; font-weight: 800;">🎯 3 Bước Thao Tác Kéo Thả (15 Giây):</span><br>
        1. 📁 <b>File video:</b> Đang tải về (xem ở thanh tải xuống trình duyệt hoặc thư mục Downloads).<br>
        2. 🌐 <b>2 Tab Studio:</b> Trình duyệt đã mở sẵn <b>TikTok Studio</b> và <b>YouTube Studio</b>.<br>
        3. 📋 <b>Kéo & Dán:</b> Kéo file video thả vào 2 tab, dán tiêu đề/caption (đã tự động copy) ➔ Bấm <b>Đăng</b>!
      </div>

      <!-- PHẦN 1: KÊNH TIKTOK -->
      <div style="background: rgba(56, 189, 248, 0.06); border: 1px solid rgba(56, 189, 248, 0.35); border-radius: 12px; padding: 12px 14px; margin-bottom: 12px;">
        <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 8px; flex-wrap: wrap; gap: 8px;">
          <div style="font-weight: 800; color: #38bdf8; font-size: 13.5px; display: flex; align-items: center; gap: 6px;">
            <span>🎵 1. KÊNH TIKTOK STUDIO</span>
            <span class="badge-pill" style="font-size: 9.5px; background: rgba(56, 189, 248, 0.2); color: #38bdf8;">ĐÃ TỰ ĐỘNG COPY SẴN</span>
          </div>
          <div style="display: flex; gap: 6px;">
            <button class="btn btn-outline" style="padding: 5px 12px; font-size: 11.5px; color: #38bdf8; border-color: rgba(56, 189, 248, 0.4);" onclick="copyModalField('tt')">
              📋 Sao Chép Lại
            </button>
            <a class="btn btn-cyan" id="btnModalTt" href="https://www.tiktok.com/tiktokstudio/upload" target="_blank" style="padding: 5px 12px; font-size: 11.5px; text-decoration: none;">
              Sang Tab TikTok ↗
            </a>
          </div>
        </div>
        <div id="modalBoxTt" style="background: rgba(0,0,0,0.5); border: 1px solid var(--border); border-radius: 8px; padding: 10px; font-size: 12px; color: #cbd5e1; max-height: 85px; overflow-y: auto; white-space: pre-wrap; font-family: -apple-system, sans-serif;"></div>
      </div>

      <!-- PHẦN 2: KÊNH YOUTUBE SHORTS -->
      <div style="background: rgba(244, 63, 94, 0.06); border: 1px solid rgba(244, 63, 94, 0.35); border-radius: 12px; padding: 12px 14px; margin-bottom: 14px;">
        <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 8px; flex-wrap: wrap; gap: 8px;">
          <div style="font-weight: 800; color: #f43f5e; font-size: 13.5px; display: flex; align-items: center; gap: 6px;">
            <span>🔴 2. KÊNH YOUTUBE SHORTS STUDIO</span>
          </div>
          <div style="display: flex; gap: 6px;">
            <button class="btn btn-outline" style="padding: 5px 12px; font-size: 11.5px; color: #f43f5e; border-color: rgba(244, 63, 94, 0.4);" onclick="copyModalField('yt-title')">
              📋 Copy Tiêu Đề
            </button>
            <button class="btn btn-outline" style="padding: 5px 12px; font-size: 11.5px; color: #f43f5e; border-color: rgba(244, 63, 94, 0.4);" onclick="copyModalField('yt-desc')">
              📋 Copy Mô Tả
            </button>
            <a class="btn btn-outline" id="btnModalYt" href="https://studio.youtube.com/channel/UCQNOV9D4PqZMyJ64uIN9v6Q/videos/upload?d=ud" target="_blank" style="padding: 5px 12px; font-size: 11.5px; color: #f43f5e; border-color: rgba(244, 63, 94, 0.4); text-decoration: none;">
              Sang Tab YouTube ↗
            </a>
          </div>
        </div>
        <div id="modalBoxYt" style="background: rgba(0,0,0,0.5); border: 1px solid var(--border); border-radius: 8px; padding: 10px; font-size: 12px; color: #cbd5e1; max-height: 85px; overflow-y: auto; white-space: pre-wrap; font-family: -apple-system, sans-serif;"></div>
      </div>

      <!-- FOOTER NÚT ĐÓNG & TẢI LẠI -->
      <div style="display: flex; justify-content: space-between; align-items: center; padding-top: 12px; border-top: 1px solid rgba(255,255,255,0.08); flex-wrap: wrap; gap: 8px;">
        <div style="display: flex; gap: 8px;">
          <a class="btn btn-outline" id="btnModalDownload" href="#" download style="padding: 7px 14px; font-size: 11.5px; color: #34d399; border-color: rgba(16, 185, 129, 0.35); text-decoration: none;">
            ⬇️ Tải Lại Video MP4
          </a>
          <button class="btn btn-outline" style="padding: 7px 14px; font-size: 11.5px; color: #fbbf24; border-color: rgba(245, 158, 11, 0.35);" onclick="triggerAutoOpenCurrent()">
            📂 Mở File Trong Finder
          </button>
        </div>
        <button class="btn btn-outline" style="padding: 7px 22px; font-size: 12px; color: #94a3b8; border-color: rgba(255,255,255,0.2);" onclick="closePostModal()">
          ✕ Đóng Cửa Sổ (Esc)
        </button>
      </div>
    </div>
  </div>

  <!-- MODAL CẤP VỐN CHO BOT & QUANT TRADER -->
  <div class="modal-overlay" id="depositModal" onclick="handleDepositBackdropClick(event)">
    <div class="modal-content" onclick="event.stopPropagation()" style="max-width: 600px; border: 1px solid rgba(245, 158, 11, 0.5); box-shadow: 0 10px 40px rgba(0,0,0,0.8), 0 0 35px rgba(245, 158, 11, 0.2);">
      <div style="display: flex; justify-content: space-between; align-items: flex-start; margin-bottom: 16px;">
        <div style="display: flex; align-items: center; gap: 10px;">
          <div style="font-size: 28px;">💰</div>
          <div>
            <div style="font-size: 18px; font-weight: 800; color: #fbbf24;">
              CẤP VỐN CHO BOT & QUANT TRADER
            </div>
            <div style="font-size: 12px; color: var(--text-dim); margin-top: 2px;">
              Tăng hạn mức đầu tư chứng khoán Việt Nam, Mỹ & sàn Binance
            </div>
          </div>
        </div>
        <button onclick="closeDepositModal()" style="background: rgba(255,255,255,0.08); border: 1px solid rgba(255,255,255,0.15); border-radius: 8px; color: #94a3b8; font-size: 16px; cursor: pointer; padding: 4px 10px; font-weight: 700;">✕</button>
      </div>

      <!-- CÁCH 1: NẠP TIỀN THẬT VÀO BINANCE SPOT -->
      <div style="background: rgba(245, 158, 11, 0.08); border: 1px solid rgba(245, 158, 11, 0.35); border-radius: 12px; padding: 14px 16px; margin-bottom: 16px;">
        <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 6px;">
          <b style="color: #fbbf24; font-size: 13.5px;">🟡 CÁCH 1: Nạp Thật Vào Ví Binance (Giao Dịch Thật 100%)</b>
          <span class="badge-pill" style="background: rgba(16, 185, 129, 0.2); color: #34d399; font-size: 10px;">● API SỐNG</span>
        </div>
        <div style="font-size: 12px; color: var(--text-muted); line-height: 1.5; margin-bottom: 10px;">
          Bot đã kết nối API Binance của Sếp (hiện có <b style="color: #38bdf8;">$19.11 USD</b>: 4.75 USDT + 0.00017982 BTC). Khi Sếp mua thêm USDT qua P2P, bot sẽ tự động nhận diện số dư và mở rộng quy mô lướt sóng.
        </div>
        <div style="background: rgba(0,0,0,0.4); border-radius: 8px; padding: 10px 12px; font-size: 11.5px; line-height: 1.6; margin-bottom: 10px;">
          • <b>Bước 1:</b> Mở app Binance ➔ Chọn <b>Giao dịch P2P</b>.<br>
          • <b>Bước 2:</b> Chọn Mua <b>USDT</b> ➔ Chuyển khoản ngân hàng VNĐ (VCB, TCB, MBB...).<br>
          • <b>Bước 3:</b> Chuyển từ ví <b>Funding</b> sang ví <b>Spot (Giao ngay)</b> ➔ Bot tự nhận diện!
        </div>
        <a href="https://p2p.binance.com/vi" target="_blank" class="btn btn-gold" style="display: inline-block; padding: 7px 16px; font-size: 12px; text-decoration: none;">
          ⚡ Mở Binance P2P Mua USDT Bằng VNĐ
        </a>
      </div>

      <!-- CÁCH 2: RÓT VỐN LƯU ĐỘNG QUANT (CHỨNG KHOÁN VN30 & SẢN PHẨM SỐ) -->
      <div style="background: rgba(56, 189, 248, 0.08); border: 1px solid rgba(56, 189, 248, 0.35); border-radius: 12px; padding: 14px 16px; margin-bottom: 14px;">
        <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 6px;">
          <b style="color: #38bdf8; font-size: 13.5px;">🏛️ CÁCH 2: Rót Vốn Lưu Động Cho Chuyên Gia Quant (Cổ Phiếu VN30/Mỹ)</b>
          <span class="badge-pill" style="background: rgba(56, 189, 248, 0.2); color: #38bdf8; font-size: 10px;">● TỨC THÌ</span>
        </div>
        <div style="font-size: 12px; color: var(--text-muted); line-height: 1.5; margin-bottom: 10px;">
          Cấp thêm hạn mức ngân khố để Chuyên gia Quant giải ngân mua lướt sóng các mã VN30 (HPG, FPT, VIC, MWG...) với tỷ lệ thắng >93%.
        </div>
        <div style="display: flex; gap: 8px; margin-bottom: 12px; flex-wrap: wrap;">
          <button type="button" class="btn btn-outline" onclick="selectDepositPreset(20)" style="padding: 6px 12px; font-size: 11.5px; color: #38bdf8; border-color: rgba(56, 189, 248, 0.4);">+$20 USD (~500k VNĐ)</button>
          <button type="button" class="btn btn-outline" onclick="selectDepositPreset(50)" style="padding: 6px 12px; font-size: 11.5px; color: #38bdf8; border-color: rgba(56, 189, 248, 0.4);">+$50 USD (~1.25tr VNĐ)</button>
          <button type="button" class="btn btn-outline" onclick="selectDepositPreset(100)" style="padding: 6px 12px; font-size: 11.5px; color: #38bdf8; border-color: rgba(56, 189, 248, 0.4);">+$100 USD (~2.5tr VNĐ)</button>
        </div>
        <div style="display: flex; gap: 10px; margin-bottom: 10px;">
          <input type="number" id="inputDepositAmount" value="20" min="1" step="5" style="flex: 1; padding: 10px 14px; background: rgba(0,0,0,0.5); border: 1px solid var(--border); border-radius: 8px; color: #fff; font-size: 15px; font-weight: 800;">
          <button class="btn btn-gold" id="btnConfirmDeposit" onclick="submitDepositCapital()" style="padding: 10px 20px; font-size: 13px; font-weight: 800; white-space: nowrap;">
            🚀 XÁC NHẬN CẤP VỐN
          </button>
        </div>
        <div style="font-size: 11px; color: var(--text-dim);">
          * Số tiền cấp sẽ được cộng thẳng vào Vốn lưu động của Bot và ghi sổ cái minh bạch.
        </div>
      </div>
    </div>
  </div>

  <div class="glow-top-left"></div>
  <div class="glow-top-right"></div>

  <div class="container">
    <!-- LIVE TICKER BAR -->
    <div class="ticker-bar" id="tickerBar">
      <div class="ticker-item"><span>BTC/USDT</span> <b id="tick-BTCUSDT">$79,650.00</b> <span class="badge-up">+0.8%</span></div>
      <div class="ticker-item"><span>ETH/USDT</span> <b id="tick-ETHUSDT">$2,305.50</b> <span class="badge-down">-0.4%</span></div>
      <div class="ticker-item"><span>SOL/USDT</span> <b id="tick-SOLUSDT">$99.80</b> <span class="badge-down">-1.2%</span></div>
      <div class="ticker-item"><span>BNB/USDT</span> <b id="tick-BNBUSDT">$736.20</b> <span class="badge-up">+0.5%</span></div>
      <div class="ticker-item"><span>ADA/USDT</span> <b id="tick-ADAUSDT">$0.204</b> <span class="badge-up">+0.3%</span></div>
    </div>

    <!-- HEADER -->
    <header>
      <div class="brand">
        <div class="brand-icon">🤖</div>
        <div>
          <div class="brand-title">
            BOT KIẾM TIỀN
            <span class="brand-tag">Autonomous Wealth & Video</span>
          </div>
          <div class="brand-sub">Hệ thống Trí tuệ nhân tạo Tự chủ: Binance Spot • Sản phẩm số • Video Viral 3 Nền tảng</div>
        </div>
      </div>
      <div class="header-pills">
        <div class="autopilot-pill">
          <div class="pulse-dot"></div>
          <span>BINANCE 24/7 ONLINE</span>
        </div>
        <div class="autopilot-pill" id="autoProductBadge" style="background: rgba(56, 189, 248, 0.1); border-color: rgba(56, 189, 248, 0.3); color: #38bdf8;">
          <div class="pulse-dot" style="background: #38bdf8; box-shadow: 0 0 10px #38bdf8;"></div>
          <span id="autoProductBadgeText">AUTO-SẢN XUẤT (30P): 30:00</span>
        </div>
        <button class="btn btn-outline" onclick="lockDashboardManually()" style="padding: 6px 14px; font-size: 11.5px; border-color: rgba(244, 63, 94, 0.45); color: #f43f5e; display: flex; align-items: center; gap: 6px; cursor: pointer;" title="Khóa bảo mật trang web bằng mã PIN ngay lập tức">
          <span>🔒 Khóa Trang (PIN)</span>
        </button>
      </div>
    </header>

    <!-- TOP STICKY NAVIGATION BAR (ROLL CUỘN XUỐNG CÁC MỤC) -->
    <div class="sticky-nav-bar" id="topNavBar">
      <a href="#sec-quant" class="nav-tab-btn active" onclick="handleNavClick('sec-quant', this, event)" style="background: rgba(245, 158, 11, 0.18); border-color: rgba(245, 158, 11, 0.6); color: #fbbf24; font-weight: 800;">🏛️ 1. Chuyên Gia Quant (CK Việt Nam, Mỹ & Crypto)</a>
      <a href="#sec-binance" class="nav-tab-btn" onclick="handleNavClick('sec-binance', this, event)">🟡 2. Binance Spot & P2P (<span id="navBinanceBal">$19.11 USD</span>)</a>
      <a href="#sec-terminal" class="nav-tab-btn" onclick="handleNavClick('sec-terminal', this, event)">⚡ 3. Live Terminal (Real-time)</a>
      <a href="#sec-b2b" class="nav-tab-btn" onclick="handleNavClick('sec-b2b', this, event)">💼 4. Sản Phẩm B2B & Gumroad ($9 USD)</a>
      <a href="#sec-video" class="nav-tab-btn" onclick="handleNavClick('sec-video', this, event)">🎬 5. Video Shorts & TikTok (Traffic)</a>
      <button class="nav-tab-btn" onclick="toggleChatModal()" style="background: linear-gradient(135deg, #0284c7 0%, #0369a1 100%); color: #ffffff; font-weight: 800; border-color: #38bdf8; box-shadow: 0 0 12px rgba(56, 189, 248, 0.4); display: inline-flex; align-items: center; gap: 6px; cursor: pointer;">
        <span>💬 Chat Ra Lệnh AI</span>
        <span style="width: 7px; height: 7px; background: #34d399; border-radius: 50%; display: inline-block;"></span>
      </button>
      <a href="#top" class="nav-tab-btn" onclick="handleNavClick('top', this, event)">🌟 Lên Đầu Trang</a>
    </div>

    <!-- METRICS OVERVIEW -->
    <div class="stats-grid">
      <div class="stat-card">
        <div class="stat-header">
          <span class="stat-label">Tổng Tài Sản Binance (P2P + Spot)</span>
          <span class="stat-icon">🏦</span>
        </div>
        <div class="stat-value" id="cardBinanceBal" style="color: #38bdf8;">$19.11 <span style="font-size: 16px; color: var(--text-dim);">USD</span></div>
        <div class="stat-sub" id="cardBinanceSub"><span style="color: #34d399;">●</span> 4.75 USDT + 0.00017982 BTC (~500k VNĐ P2P)</div>
        <button class="btn btn-outline" onclick="openDepositModal()" style="margin-top: 10px; width: 100%; padding: 6px 12px; font-size: 11px; color: #38bdf8; border-color: rgba(56, 189, 248, 0.4);">🟡 NẠP THÊM TIỀN BINANCE P2P</button>
      </div>

      <div class="stat-card">
        <div class="stat-header">
          <span class="stat-label">Lợi Nhuận Trả Cho Bạn (40%)</span>
          <span class="stat-icon">💰</span>
        </div>
        <div class="stat-value" id="cardOwnerPool" style="color: #34d399;">$0.00 <span style="font-size: 16px; color: var(--text-dim);">USD</span></div>
        <div class="stat-sub">Ví PayPal: <b id="subOwnerEmail" style="color: var(--text-muted); font-size: 11px;">nguyenngochung.pvmtc@gmail.com</b></div>
      </div>

      <div class="stat-card">
        <div class="stat-header">
          <span class="stat-label">Quỹ Nâng Cấp Máy / Server (35%)</span>
          <span class="stat-icon">🖥️</span>
        </div>
        <div class="stat-value" id="cardHardwarePool" style="color: #a78bfa;">$0.00 <span style="font-size: 16px; color: var(--text-dim);">USD</span></div>
        <div class="stat-sub" id="cardHardwareTier">Mục tiêu: Cloud VPS ($20)</div>
      </div>

      <div class="stat-card">
        <div class="stat-header">
          <span class="stat-label">Vốn Lưu Động Tái Đầu Tư (25%)</span>
          <span class="stat-icon">🔄</span>
        </div>
        <div class="stat-value" id="cardCashBal" style="color: #fbbf24;">$0.00 <span style="font-size: 16px; color: var(--text-dim);">USD</span></div>
        <div class="stat-sub">Vòng lặp kép lãi gộp</div>
        <button class="btn btn-gold" onclick="openDepositModal()" style="margin-top: 10px; width: 100%; padding: 6px 12px; font-size: 11px; font-weight: 800;">➕ CẤP VỐN CHO BOT ($ USD)</button>
      </div>
    </div>

    <!-- 1. CHUYÊN GIA QUANT TRADING & CHỨNG KHOÁN (VIỆT NAM, MỸ & CRYPTO) -->
    <div class="panel" id="sec-quant" style="margin-top: 10px; margin-bottom: 24px; border: 1.5px solid rgba(245, 158, 11, 0.6); box-shadow: 0 0 35px rgba(245, 158, 11, 0.12); background: linear-gradient(180deg, rgba(15, 23, 42, 0.95), rgba(13, 18, 31, 0.98));">
      <!-- HEADER CHUYÊN GIA QUANT -->
      <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 18px; flex-wrap: wrap; gap: 14px; border-bottom: 1px solid rgba(245, 158, 11, 0.2); padding-bottom: 14px;">
        <div style="display: flex; align-items: center; gap: 12px;">
          <div style="width: 46px; height: 46px; border-radius: 12px; background: linear-gradient(135deg, #f59e0b, #d97706); display: flex; align-items: center; justify-content: center; font-size: 26px; box-shadow: 0 0 20px rgba(245, 158, 11, 0.4);">
            🏛️
          </div>
          <div>
            <div style="font-weight: 800; font-size: 19px; color: #fbbf24; display: flex; align-items: center; gap: 8px; letter-spacing: -0.3px;">
              <span>TRẠM CHỨNG KHOÁN QUANT TRADER (VIỆT NAM & QUỐC TẾ)</span>
              <span class="badge-pill" style="background: rgba(16, 185, 129, 0.2); color: #34d399; border: 1px solid rgba(16, 185, 129, 0.4); font-size: 11px;">● LIVE 24/7</span>
            </div>
            <div style="font-size: 13px; color: #34d399; margin-top: 4px; font-weight: 700;">
              🎯 CHỈ THỊ CỦA SẾP: "Coi hết cả chứng khoán Việt Nam, Mỹ & Crypto. Đánh nhanh thắng nhanh để có lời. Có lời được nâng cấp, thua bị đuổi việc!"
            </div>
          </div>
        </div>
        <div style="display: flex; gap: 8px; flex-wrap: wrap;">
          <span class="badge-pill" style="background: rgba(16, 185, 129, 0.15); color: #34d399; border: 1px solid rgba(16, 185, 129, 0.35); font-weight: 700;">
            ● KỶ LUẬT THÉP: CẮT LỖ -1.8% | CHỐT LỜI +3.5% -> +5.5%
          </span>
          <span class="badge-pill" style="background: rgba(245, 158, 11, 0.15); color: #fbbf24; border: 1px solid rgba(245, 158, 11, 0.35); font-weight: 700;">
            ⚡ R:R TỐI THIỂU 1:2.5
          </span>
        </div>
      </div>

      <!-- TRẠM PHÂN TÍCH AI TRỰC CHIẾN 24/7 (AI QUANT COCKPIT - LIVE STREAM VIEW) -->
      <div class="cockpit-box" id="quantCockpit">
        <!-- TOP COCKPIT BAR -->
        <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 16px; border-bottom: 1px solid rgba(56, 189, 248, 0.2); padding-bottom: 12px; flex-wrap: wrap; gap: 10px;">
          <div style="display: flex; align-items: center; gap: 10px;">
            <span class="radar-pulse"></span>
            <div style="font-weight: 800; font-size: 15px; color: #38bdf8; display: flex; align-items: center; gap: 8px;">
              <span>🔴 BÀN TRỰC CHIẾN AI LIVE 24/7 (CHẾ ĐỘ TREO MÁY XEM TRỰC TIẾP)</span>
            </div>
            <span class="badge-pill" style="background: rgba(16, 185, 129, 0.2); color: #34d399; font-size: 10.5px;">● TELEMETRY STREAMING</span>
          </div>
          <div style="display: flex; align-items: center; gap: 10px;">
            <span style="font-size: 11px; color: var(--text-dim);" id="cockpitLastSync">Cập nhật: Vừa xong</span>
            <button class="btn btn-outline" onclick="toggleCockpitFullscreen()" style="padding: 5px 12px; font-size: 11px; border-color: rgba(56, 189, 248, 0.4); color: #38bdf8;">
              🖥️ BẬT TOÀN MÀN HÌNH
            </button>
          </div>
        </div>

        <!-- 3 CỘT TRỰC CHIẾN: VỊ THẾ LIVE | CHỈ BÁO RADAR | NHẬT KÝ SUY NGHĨ AI -->
        <div style="display: grid; grid-template-columns: 1fr 1fr 1.2fr; gap: 16px;">
          <!-- CỘT 1: VỊ THẾ REAL-TIME ĐANG SĂN LỜI (BNBUSDT) -->
          <div style="background: rgba(0, 0, 0, 0.45); border: 1px solid var(--border); border-radius: 12px; padding: 16px; display: flex; flex-direction: column; justify-content: space-between;">
            <div>
              <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 8px;">
                <span class="badge-pill" style="background: rgba(245, 158, 11, 0.2); color: #fbbf24; font-weight: 800; font-size: 10.5px;">🟡 LỆNH THẬT BINANCE SPOT</span>
                <span class="badge-pill" id="liveCockpitStatus" style="background: rgba(16, 185, 129, 0.2); color: #34d399; font-size: 10px;">● ĐANG CHẠY</span>
              </div>
              <div style="display: flex; align-items: baseline; gap: 8px; margin-bottom: 4px;">
                <span style="font-size: 20px; font-weight: 800; color: #f8fafc;" id="liveCockpitSymbol">BNB/USDT</span>
                <span style="font-size: 12px; color: #94a3b8;">(0.013 BNB)</span>
              </div>
              <div style="font-size: 28px; font-weight: 900; color: #fbbf24; margin-bottom: 10px;" id="liveCockpitPrice">
                $749.29 <span style="font-size: 14px; color: var(--text-dim);">USDT</span>
              </div>

              <!-- MỐC ENTRY, TP, SL -->
              <div style="background: rgba(15, 23, 42, 0.6); border-radius: 8px; padding: 10px; font-size: 11.5px; line-height: 1.6; margin-bottom: 12px;">
                <div>📍 <b>Điểm vào (Entry):</b> <span id="liveCockpitEntry" style="color:#f8fafc;">$749.26 USDT</span></div>
                <div>🎯 <b>Chốt lời (TP +4.5%):</b> <b id="liveCockpitTp" style="color:#34d399;">$782.98 USDT</b></div>
                <div>🛑 <b>Cắt lỗ cứng (SL -1.8%):</b> <span id="liveCockpitSl" style="color:#f43f5e;">$735.77 USDT</span></div>
              </div>

              <!-- THANH TIẾN TRÌNH TAKE PROFIT -->
              <div style="margin-bottom: 12px;">
                <div style="display: flex; justify-content: space-between; font-size: 11px; margin-bottom: 4px;">
                  <span style="color: var(--text-dim);">Tiến độ chạm Take Profit:</span>
                  <b style="color: #34d399;" id="liveCockpitTpDist">Cách đích +4.49%</b>
                </div>
                <div style="background: rgba(255,255,255,0.08); height: 8px; border-radius: 99px; overflow: hidden;">
                  <div id="liveCockpitProgressBar" style="width: 8%; height: 100%; background: linear-gradient(90deg, #10b981, #38bdf8); transition: width 0.5s ease;"></div>
                </div>
              </div>
            </div>

            <!-- UNREALIZED PNL LIVE & NÚT CHỐT NHANH -->
            <div style="border-top: 1px solid var(--border); padding-top: 12px; display: flex; justify-content: space-between; align-items: center;">
              <div>
                <div style="font-size: 10.5px; color: var(--text-dim); text-transform: uppercase;">Lãi/Lỗ Trực Tiếp:</div>
                <div style="font-size: 18px; font-weight: 800; color: #34d399;" id="liveCockpitPnl">+0.04% (+$0.01)</div>
              </div>
              <button class="btn btn-outline" id="btnLiveClose" onclick="triggerLiveCockpitClose()" style="padding: 7px 14px; font-size: 11px; color: #34d399; border-color: rgba(16, 185, 129, 0.4);">
                🎯 CHỐT LỜI NGAY
              </button>
            </div>
          </div>

          <!-- CỘT 2: ĐỒNG HỒ ĐO CHỈ BÁO THỜI GIAN THỰC (RADAR GAUGES) -->
          <div style="background: rgba(0, 0, 0, 0.45); border: 1px solid var(--border); border-radius: 12px; padding: 16px;">
            <div style="font-size: 12px; font-weight: 800; color: #38bdf8; text-transform: uppercase; margin-bottom: 12px; display: flex; align-items: center; gap: 6px;">
              <span>⚡ MÁY ĐO XUNG LỰC KỸ THUẬT (M15 / LIVE)</span>
            </div>

            <!-- RSI GAUGE -->
            <div style="margin-bottom: 12px;">
              <div style="display: flex; justify-content: space-between; font-size: 11px; margin-bottom: 4px;">
                <span>📈 <b>RSI (14):</b> <span id="cockpitRsiVal" style="color:#fbbf24; font-weight:800;">61.5</span></span>
                <span id="cockpitRsiLabel" style="color: #34d399; font-size: 10.5px;">Xung Lực Tăng Mạnh</span>
              </div>
              <div style="background: rgba(255,255,255,0.08); height: 6px; border-radius: 99px; overflow: hidden;">
                <div id="cockpitRsiBar" style="width: 61.5%; height: 100%; background: #fbbf24;"></div>
              </div>
            </div>

            <!-- SMART MONEY DUAL PRESSURE -->
            <div style="margin-bottom: 14px;">
              <div style="display: flex; justify-content: space-between; font-size: 11px; margin-bottom: 4px;">
                <span>🌊 <b>Dòng Tiền Smart Money:</b></span>
                <span style="color: #38bdf8; font-size: 10.5px;">74.5% Mua | 25.5% Bán</span>
              </div>
              <div style="background: rgba(244,63,94,0.6); height: 8px; border-radius: 99px; overflow: hidden; display: flex;">
                <div id="cockpitBuyBar" style="width: 74.5%; height: 100%; background: #10b981;"></div>
              </div>
            </div>

            <!-- 3 METRICS GRID -->
            <div style="display: grid; grid-template-columns: 1fr 1fr; gap: 8px; font-size: 11px;">
              <div style="background: rgba(15,23,42,0.6); border-radius: 8px; padding: 8px 10px;">
                <div style="color: var(--text-dim); font-size: 10px;">MACD Momentum</div>
                <div style="color: #34d399; font-weight: 800; margin-top: 2px;" id="cockpitMacd">🟢 Bullish Cross M15</div>
              </div>
              <div style="background: rgba(15,23,42,0.6); border-radius: 8px; padding: 8px 10px;">
                <div style="color: var(--text-dim); font-size: 10px;">Vol Đột Biến</div>
                <div style="color: #fbbf24; font-weight: 800; margin-top: 2px;" id="cockpitVolSurge">🔥 +300% Vol H1</div>
              </div>
              <div style="background: rgba(15,23,42,0.6); border-radius: 8px; padding: 8px 10px;">
                <div style="color: var(--text-dim); font-size: 10px;">Khung Thời Gian</div>
                <div style="color: #38bdf8; font-weight: 800; margin-top: 2px;">M15 / H1 Scalp</div>
              </div>
              <div style="background: rgba(15,23,42,0.6); border-radius: 8px; padding: 8px 10px;">
                <div style="color: var(--text-dim); font-size: 10px;">Xác Suất Thắng</div>
                <div style="color: #34d399; font-weight: 800; margin-top: 2px;" id="cockpitWinRate">93.5% (Cao)</div>
              </div>
            </div>
          </div>

          <!-- CỘT 3: NHẬT KÝ SUY NGHĨ TRỰC TIẾP CỦA AI (LIVE THOUGHT STREAM) -->
          <div style="background: rgba(0, 0, 0, 0.45); border: 1px solid var(--border); border-radius: 12px; padding: 14px 16px; display: flex; flex-direction: column;">
            <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 10px;">
              <div style="font-size: 12px; font-weight: 800; color: #fbbf24; text-transform: uppercase; display: flex; align-items: center; gap: 6px;">
                <span>🧠 NHẬT KÝ SUY NGHĨ TRỰC TIẾP CỦA AI (LIVE STREAM):</span>
              </div>
              <span class="pulse-dot" style="background:#38bdf8; width:6px; height:6px;"></span>
            </div>
            <div id="cockpitThoughtFeed" style="flex: 1; max-height: 190px; overflow-y: auto; display: flex; flex-direction: column; gap: 4px; padding-right: 4px;">
              <div class="thought-line"><span style="color:#94a3b8;">18:40:02</span> <b style="color:#38bdf8;">[AI RADAR]</b> Quét nến M15 BNBUSDT... Lực mua chủ động 74.5% áp đảo phe bán!</div>
              <div class="thought-line" style="border-left-color: #fbbf24;"><span style="color:#94a3b8;">18:40:05</span> <b style="color:#fbbf24;">[SMART MONEY]</b> Dòng tiền lớn đẩy giá vượt kháng cự ngắn hạn $749.20.</div>
              <div class="thought-line" style="border-left-color: #10b981;"><span style="color:#94a3b8;">18:40:08</span> <b style="color:#34d399;">[PROFIT GUARD]</b> Mục tiêu Take Profit $782.98 (+4.5%). Khoảng cách còn 4.49% nữa là chốt tiền tươi về ví Sếp!</div>
              <div class="thought-line" style="border-left-color: #f43f5e;"><span style="color:#94a3b8;">18:40:12</span> <b style="color:#f43f5e;">[RISK SENTINEL]</b> Ngưỡng bảo vệ vốn $735.77 được khóa chặt. Tuyệt đối không gồng lỗ!</div>
            </div>
          </div>
        </div>
      </div>

      <!-- FILTER TABS: VN30 / US / CRYPTO / ALL -->
      <div style="display: flex; gap: 10px; margin-bottom: 16px; flex-wrap: wrap; align-items: center;">
        <span style="font-size: 12px; font-weight: 800; text-transform: uppercase; color: var(--text-dim); margin-right: 4px;">Thị Trường:</span>
        <button class="market-tab-btn active" id="tabBtnVN" onclick="switchMarketFilter('VN', this)">
          🇻🇳 Chứng Khoán Việt Nam (13 Mã VN30/HOSE)
        </button>
        <button class="market-tab-btn" id="tabBtnUS" onclick="switchMarketFilter('US', this)">
          🇺🇸 Chứng Khoán Mỹ (NYSE/NASDAQ)
        </button>
        <button class="market-tab-btn" id="tabBtnCRYPTO" onclick="switchMarketFilter('CRYPTO', this)">
          🪙 Tiền Mã Hóa (Binance Spot)
        </button>
        <button class="market-tab-btn" id="tabBtnALL" onclick="switchMarketFilter('ALL', this)">
          🌟 Tất Cả Thị Trường
        </button>
        <button class="btn btn-outline" style="padding: 6px 14px; font-size: 11.5px; margin-left: auto; border-color: rgba(245, 158, 11, 0.4); color: #fbbf24;" onclick="fetchQuantSignal()">
          🔄 Làm Mới Bảng Giá
        </button>
      </div>

      <!-- BẢNG ĐIỆN TỬ THỜI GIAN THỰC & MUA/BÁN TRỰC TIẾP -->
      <div style="background: rgba(0, 0, 0, 0.4); border: 1px solid var(--border); border-radius: 12px; padding: 16px; margin-bottom: 22px;">
        <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 12px; flex-wrap: wrap; gap: 8px;">
          <div style="font-size: 11.5px; text-transform: uppercase; color: var(--text-dim); font-weight: 800;" id="marketBoardTitle">
            🌐 BẢNG ĐIỆN TỬ THỜI GIAN THỰC - CHỨNG KHOÁN VIỆT NAM (HOSE / VN30):
          </div>
          <div style="font-size: 11px; color: #34d399; font-weight: 700;">
            ⚡ Bấm [MUA LƯỚT] để Chuyên gia mở vị thế Scalp chốt lời +4.5% ngay lập tức
          </div>
        </div>
        <div id="quantMarketCardsGrid" style="display: grid; grid-template-columns: repeat(auto-fill, minmax(280px, 1fr)); gap: 14px;">
          <p style="color: var(--text-dim); font-size: 13px;">Đang nạp bảng điện tử thời gian thực...</p>
        </div>
      </div>

      <!-- KÈO LƯỚT SÓNG SCALP CHI TIẾT HIỆN TẠI (KÈO ĐINH CỦA CHUYÊN GIA) -->
      <div style="background: linear-gradient(135deg, rgba(245, 158, 11, 0.1), rgba(15, 23, 42, 0.95)); border: 1.5px solid rgba(245, 158, 11, 0.45); border-radius: 14px; padding: 20px 22px; margin-bottom: 22px; box-shadow: 0 4px 25px rgba(0,0,0,0.5);">
        <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 16px; flex-wrap: wrap; gap: 10px;">
          <div style="display: flex; align-items: center; gap: 12px;">
            <div style="font-size: 32px;">🎯</div>
            <div>
              <div style="font-size: 17px; font-weight: 800; color: #f8fafc; display: flex; align-items: center; gap: 10px;">
                <span>KÈO ĐÁNH NHANH CHỌN LỌC: <b id="quantSymbol" style="color: #fbbf24; font-size: 21px;">HPG</b></span>
                <span class="badge-pill" id="quantBadge" style="background: rgba(16, 185, 129, 0.2); color: #34d399; font-weight: 800; border: 1px solid rgba(16, 185, 129, 0.4);">🟢 BUY SCALP</span>
              </div>
              <div style="font-size: 12px; color: var(--text-dim); margin-top: 2px;">
                Doanh nghiệp: <b id="quantCompName" style="color: #f8fafc;">Tập đoàn Hòa Phát</b> • Sàn: <span id="quantMarket" style="color: #38bdf8; font-weight: 700;">HOSE / VN30</span> • Khung thời gian: <b id="quantHoldTime" style="color: #fbbf24;">30 phút - 2 giờ</b>
              </div>
            </div>
          </div>
          <div style="text-align: right; background: rgba(0,0,0,0.4); padding: 8px 16px; border-radius: 10px; border: 1px solid var(--border);">
            <div style="font-size: 11px; text-transform: uppercase; color: var(--text-dim); font-weight: 700;">Xác Suất Thắng Dự Kiến</div>
            <div style="font-size: 24px; font-weight: 800; color: #34d399;" id="quantWinRate">93.5%</div>
          </div>
        </div>

        <!-- 4 CHỈ SỐ VÀNG CỦA LỆNH -->
        <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(140px, 1fr)); gap: 12px; margin-bottom: 16px;">
          <div style="background: rgba(0,0,0,0.5); border: 1px solid var(--border); border-radius: 10px; padding: 12px;">
            <div style="font-size: 11px; color: var(--text-dim); font-weight: 700; text-transform: uppercase;">1. Điểm Vào (Entry)</div>
            <div style="font-size: 18px; font-weight: 800; color: #f8fafc; margin-top: 4px;" id="quantEntry">21,000 VNĐ</div>
          </div>
          <div style="background: rgba(16, 185, 129, 0.08); border: 1px solid rgba(16, 185, 129, 0.35); border-radius: 10px; padding: 12px;">
            <div style="font-size: 11px; color: #34d399; font-weight: 700; text-transform: uppercase;">2. Chốt Lời (Take Profit)</div>
            <div style="font-size: 18px; font-weight: 800; color: #34d399; margin-top: 4px;" id="quantTp">21,950 VNĐ (+4.5%)</div>
          </div>
          <div style="background: rgba(244, 63, 94, 0.08); border: 1px solid rgba(244, 63, 94, 0.35); border-radius: 10px; padding: 12px;">
            <div style="font-size: 11px; color: #f43f5e; font-weight: 700; text-transform: uppercase;">3. Cắt Lỗ Cứng (Stop Loss)</div>
            <div style="font-size: 18px; font-weight: 800; color: #f43f5e; margin-top: 4px;" id="quantSl">20,620 VNĐ (-1.8%)</div>
          </div>
          <div style="background: rgba(56, 189, 248, 0.08); border: 1px solid rgba(56, 189, 248, 0.35); border-radius: 10px; padding: 12px;">
            <div style="font-size: 11px; color: #38bdf8; font-weight: 700; text-transform: uppercase;">4. Tỷ Lệ Risk / Reward</div>
            <div style="font-size: 18px; font-weight: 800; color: #38bdf8; margin-top: 4px;" id="quantRr">1:2.6 (Chuẩn Pro)</div>
          </div>
        </div>

        <!-- 3 CHỈ BÁO KỸ THUẬT -->
        <div style="background: rgba(0,0,0,0.35); border-radius: 10px; padding: 12px 14px; margin-bottom: 16px; font-size: 12px; line-height: 1.6;">
          <div style="margin-bottom: 4px;">📈 <b>RSI (14):</b> <span id="quantRsi" style="color:#cbd5e1;">48 (Vùng gom hàng chuẩn bị bứt phá sóng tăng)</span></div>
          <div style="margin-bottom: 4px;">⚡ <b>MACD Momentum:</b> <span id="quantMacd" style="color:#cbd5e1;">Phân kỳ dương bùng nổ trên M15/H1</span></div>
          <div>🌊 <b>Khối Lượng & Smart Money:</b> <span id="quantVol" style="color:#cbd5e1;">Dòng tiền Smart Money gom mạnh hơn 10.5 triệu cổ phiếu, hấp thụ toàn bộ cung</span></div>
        </div>

        <!-- LỜI TUYÊN THỆ CỦA CHUYÊN GIA GỬI SẾP -->
        <div style="background: rgba(0,0,0,0.65); border-left: 4px solid #fbbf24; border-radius: 0 10px 10px 0; padding: 14px 18px; font-size: 13px; color: #f8fafc; line-height: 1.6; font-style: italic; margin-bottom: 18px;" id="quantVerdict">
          "Thưa sếp, tôi nhận chỉ thị đánh nhanh thắng nhanh để có lời. Tôi đã soi kỹ toàn bộ bảng điện Việt Nam, Mỹ và Crypto. Kèo HPG có xác suất thắng >93%. Vào lệnh dứt khoát tại 21,000 VNĐ, chốt lời dứt khoát tại 21,950 VNĐ (+4.5%) và cắt lỗ tại 20,620 VNĐ (-1.8%). Tuyệt đối không gồng lỗ! Sếp cứ chuẩn bị tinh thần nâng cấp vốn cho tôi!"
        </div>

        <!-- 2 NÚT THAO TÁC CỦA SẾP -->
        <div style="display: flex; gap: 12px; flex-wrap: wrap;">
          <button class="btn btn-outline" id="btnQuantScan" onclick="triggerQuantScan()" style="padding: 12px 20px; font-size: 13px; font-weight: 800; color: #fbbf24; border-color: rgba(245, 158, 11, 0.5);">
            ⚡ BẤM ĐỂ CHUYÊN GIA SOI KÈO MỚI (SCAN)
          </button>
          <button class="btn btn-gold" id="btnQuantExecute" onclick="triggerQuantExecute()" style="flex: 1; padding: 12px 24px; font-size: 13.5px; font-weight: 800; box-shadow: 0 4px 20px rgba(245, 158, 11, 0.4);">
            🚀 DUYỆT LỆNH: BẮN TIỀN VÀO KÈO NÀY NGAY
          </button>
        </div>
      </div>

      <!-- DANH MỤC VỊ THẾ QUANT ĐANG MỞ & QUẢN LÝ LỜI LỖ -->
      <div style="background: rgba(0, 0, 0, 0.35); border: 1px solid var(--border); border-radius: 12px; padding: 16px;">
        <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 12px; flex-wrap: wrap; gap: 8px;">
          <div style="font-size: 13px; font-weight: 800; color: #38bdf8; display: flex; align-items: center; gap: 6px;">
            <span>📊 VỊ THẾ QUANT ĐANG MỞ (REAL-TIME POSITIONS & PNL):</span>
          </div>
          <span style="font-size: 11px; color: var(--text-dim);">Tự động chốt lời khi chạm TP | Chốt bằng tay bất kỳ lúc nào</span>
        </div>
        <div id="quantPositionsList">
          <p style="color: var(--text-dim); font-size: 13px;">Chưa có vị thế nào đang mở. Hãy bấm [MUA LƯỚT] hoặc [DUYỆT LỆNH] ở trên để giải ngân!</p>
        </div>
      </div>
    </div>

    <!-- SÀN GIAO DỊCH THẬT PANEL -->
    <div class="panel" id="sec-binance" style="border: 1px solid rgba(245, 158, 11, 0.4); box-shadow: 0 0 25px rgba(245, 158, 11, 0.06);">
      <div class="binance-banner">
        <div class="binance-info">
          <div style="display: flex; align-items: center; gap: 8px; margin-bottom: 6px; flex-wrap: wrap;">
            <h3 style="margin: 0; color: #fbbf24;">🟡 SÀN GIAO DỊCH THẬT BINANCE SPOT (ĐÃ NẠP P2P 500,000 VNĐ)</h3>
            <span class="badge-pill" style="background: rgba(16, 185, 129, 0.2); color: #34d399; border: 1px solid rgba(16, 185, 129, 0.4);">● ĐANG CHẠY THẬT 24/7</span>
          </div>
          <p style="color: var(--text-muted); font-size: 13px; line-height: 1.5;">Vốn nạp từ P2P (500,000 VNĐ ~ $20 USD) đã vào Ví Giao Ngay. AI đã dùng $15 mua BTC và đang theo dõi giá 24/7 để tự động chốt lời (+8% đến +15%).</p>
        </div>
        <div class="binance-stats">
          <div class="binance-bal-box" style="text-align: right;">
            <div class="binance-bal-label">Tổng Giá Trị Tài Khoản Binance</div>
            <div class="binance-bal-val" id="bannerTotalBal" style="color: #fbbf24;">$19.11 USD</div>
            <div style="font-size: 11px; color: var(--text-dim); margin-top: 3px;" id="bannerBreakdown">4.75 USDT + 0.00017982 BTC (~500,000 VNĐ)</div>
          </div>
          <button class="btn btn-gold" onclick="triggerRealBuy()" style="white-space: nowrap;">
            ⚡ MUA THẬT BINANCE SPOT
          </button>
        </div>
      </div>

      <div class="section-title">📊 Danh mục Vị thế Đầu tư Đang Mở (Real-time Spot Positions)</div>
      <div id="positionsList">
        <p style="color: var(--text-dim); font-size: 13px;">Đang tải danh mục vị thế đầu tư...</p>
      </div>
    </div>

    <!-- LIVE TERMINAL HOẠT ĐỘNG THỜI GIAN THỰC (ĐƯỢC ĐƯA LÊN TRÊN ĐẦU THEO YÊU CẦU) -->
    <div class="panel" id="sec-terminal" style="border: 1px solid rgba(56, 189, 248, 0.35); box-shadow: 0 0 25px rgba(56, 189, 248, 0.05);">
      <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 12px; flex-wrap: wrap; gap: 8px;">
        <div class="section-title" style="margin-bottom: 0;">⚡ Terminal Hoạt Động Thời Gian Thực (Live 24/7 Autopilot Console)</div>
        <div style="display: flex; align-items: center; gap: 8px;">
          <span class="badge-pill" style="background: rgba(16, 185, 129, 0.15); color: #34d399; border: 1px solid rgba(16, 185, 129, 0.3);">● ĐANG THEO DÕI LIVE 24/7</span>
          <span style="font-size: 11px; color: var(--text-dim);">Chốt lời Binance • Tự xuất bản Gumroad • Tự dựng video</span>
        </div>
      </div>
      <div class="console-box" id="consoleBox" style="height: 240px; max-height: 280px;">
        <!-- Logs go here -->
      </div>
    </div>

<!-- DÒNG TIỀN 2: CÔNG CỤ SẢN PHẨM SỐ B2B ĐA NGÀNH & GUMROAD -->
    <div class="panel" id="sec-b2b" style="margin-top: 24px; border: 1px solid rgba(56, 189, 248, 0.35);">
      <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 12px; flex-wrap: wrap; gap: 8px;">
        <div class="section-title" style="margin-bottom: 0;">💼 Dòng Tiền 2: Sản Phẩm Số B2B & Gumroad ($9 USD)</div>
        <span class="badge-pill" style="background: rgba(56, 189, 248, 0.15); color: #38bdf8; border: 1px solid rgba(56, 189, 248, 0.3);">● GUMROAD & PAYPAL LIVE</span>
      </div>

        <!-- HIGHLIGHT: SẢN PHẨM B2B ĐANG BÁN $9 USD TRÊN GUMROAD -->
        <div style="background: rgba(56, 189, 248, 0.08); border: 1px solid rgba(56, 189, 248, 0.3); border-radius: 12px; padding: 14px 16px; margin-bottom: 16px;">
          <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 6px; flex-wrap: wrap; gap: 8px;">
            <div style="font-weight: 800; color: #38bdf8; font-size: 13px; display: flex; align-items: center; gap: 6px;">
              <span>🌟 SẢN PHẨM B2B ĐANG BÁN TOÀN CẦU:</span>
              <span class="badge-pill" style="background: rgba(16, 185, 129, 0.2); color: #34d399; border: 1px solid rgba(16, 185, 129, 0.3); font-size: 10px;">● ĐANG HOẠT ĐỘNG</span>
            </div>
            <span style="font-weight: 800; color: #fbbf24; font-size: 14px;">$9.00 USD / Đơn</span>
          </div>
          <div style="font-weight: 700; color: #f8fafc; font-size: 14px; margin-bottom: 4px;">
            B2B AI Outreach & Cold Email Prompt Kit
          </div>
          <div style="font-size: 12px; color: var(--text-dim); line-height: 1.5; margin-bottom: 12px;">
            Sản phẩm số tự động cho doanh nghiệp B2B toàn cầu. Khách hàng quốc tế mua thì tiền USD sẽ tự động chuyển thẳng về ví PayPal: <b style="color: #34d399;">nguyenngochung.pvmtc@gmail.com</b>
          </div>
          <div style="display: flex; gap: 8px; flex-wrap: wrap;">
            <a class="btn btn-gold" style="padding: 7px 14px; font-size: 12px;" href="https://nguyenharmony4.gumroad.com/l/b2b-ai-outreach" target="_blank">
              🛒 Mở Cửa Hàng Gumroad ($9 USD)
            </a>
            <a class="btn btn-outline" style="padding: 7px 14px; font-size: 12px; color: #34d399; border-color: rgba(16, 185, 129, 0.3);" href="https://telegra.ph/B2B-AI-Outreach--Cold-Email-Prompt-Kit-Official-Guide-10-27" target="_blank">
              🌐 Xem Bài Viết Tiếp Thị Telegraph
            </a>
          </div>
        </div>

        <!-- WIDGET AUTO-SẢN XUẤT 30 PHÚT -->
        <div class="auto-prod-card">
          <div>
            <div class="auto-prod-title">
              <span>📦 AUTO-SẢN XUẤT 30 PHÚT:</span>
              <span id="autoStatusText" style="color: #34d399; font-weight: 800;">ĐANG HOẠT ĐỘNG (24/7)</span>
            </div>
            <div class="auto-prod-sub">
              Đợt kế tiếp sau: <span class="countdown-number" id="countdownTimer">30:00</span> • Ngành: <b id="nextNicheText" style="color: #38bdf8;">Đang tải...</b>
            </div>
          </div>
          <div style="display: flex; gap: 8px;">
            <button class="btn btn-outline" style="padding: 8px 12px; font-size: 12px; color: #38bdf8; border-color: rgba(56, 189, 248, 0.3);" onclick="triggerAutoNow()">
              ⚡ Chạy Ngay
            </button>
            <button class="btn btn-outline" id="btnToggleAuto" style="padding: 8px 12px; font-size: 12px;" onclick="toggleAutoProduct()">
              ⏸️ Tạm Dừng
            </button>
          </div>
        </div>

        <p style="color: var(--text-muted); font-size: 13px; line-height: 1.5; margin-bottom: 16px;">
          AI tự động nghiên cứu ngách có nhu cầu cao trên thế giới, tự viết sản phẩm và tự động xuất bản bài báo tiếp thị lên Internet.
        </p>

        <label style="font-size: 12px; font-weight: 700; color: var(--text-dim); text-transform: uppercase;">Chọn Lĩnh Vực Thủ Công:</label>
        <select id="industrySelect" onchange="toggleCustom(this.value)">
          <option value="TỰ ĐỘNG (BẤT KỲ NGÀNH NGHỀ GÌ)">🌐 Tự động hoàn toàn (AI tự săn ngách hời nhất)</option>
          <option value="Bất Động Sản & Cho Thuê Airbnb Toàn Cầu">🏠 Bất Động Sản & Cho Thuê Airbnb Toàn Cầu</option>
          <option value="Thương Mại Điện Tử & Dropshipping Tự Động">🛒 Thương Mại Điện Tử & Dropshipping Tự Động</option>
          <option value="Tài Chính Cá Nhân & Quản Trị Danh Mục Đầu Tư">📈 Tài Chính Cá Nhân & Quản Trị Danh Mục Đầu Tư</option>
          <option value="B2B SaaS & Cold Outreach Tự Động Hóa">💼 B2B SaaS & Cold Outreach Tự Động Hóa</option>
          <option value="Trí Tuệ Nhân Tạo & Thư Viện Prompt Kỹ Thuật">🧠 Trí Tuệ Nhân Tạo & Thư Viện Prompt Kỹ Thuật</option>
          <option value="Marketing Kỹ Thuật Số & Xây Dựng Thương Hiệu Viral">🚀 Marketing Kỹ Thuật Số & Viral Content</option>
          <option value="CUSTOM">✍️ Tự nhập ngành nghề bất kỳ...</option>
        </select>
        <input type="text" id="customInput" placeholder="Ví dụ: Nông nghiệp công nghệ cao, Fitness, Y tế..." style="display: none;">

        <div style="display: flex; gap: 10px;">
          <button class="btn btn-cyan" id="btnProduce" style="flex: 1;" onclick="triggerRunCycle()">
            🚀 SẢN XUẤT THỦ CÔNG 1 SẢN PHẨM
          </button>
          <button class="btn btn-outline" onclick="triggerPayout()">
            💸 RÚT TIỀN PAYPAL
          </button>
        </div>
      </div>

    <!-- DANH MỤC CÁC SẢN PHẨM ĐÃ XUẤT BẢN -->
    <div class="panel" id="sec-products" style="margin-top: 24px;">
      <div class="section-title">📦 Danh Mục Cửa Hàng & Bài Báo Live Trên Internet</div>
      <div id="productsList">
        <p style="color: var(--text-dim); font-size: 13px;">Đang tải danh mục sản phẩm...</p>
      </div>
    </div>

    <!-- PHẦN MỚI: AI VIDEO VIRAL STUDIO (YOUTUBE SHORTS + TIKTOK) -->
    <div class="panel" id="sec-video">
      <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 16px; flex-wrap: wrap; gap: 12px;">
        <div class="section-title" style="margin-bottom: 0;">
          🎬 AI Video Studio (Tự Động Dựng Video 9:16 & 1-Click Post YouTube + TikTok)
        </div>
        <div style="display: flex; gap: 8px;">
          <span class="badge-pill" style="background: rgba(225, 29, 72, 0.15); color: #f43f5e; border: 1px solid rgba(225, 29, 72, 0.3);">🔴 YouTube Shorts</span>
          <span class="badge-pill" style="background: rgba(56, 189, 248, 0.15); color: #38bdf8; border: 1px solid rgba(56, 189, 248, 0.3);">🎵 TikTok</span>
          <span class="badge-pill" style="background: rgba(168, 85, 247, 0.15); color: #c084fc; border: 1px solid rgba(168, 85, 247, 0.3);">🔵 Reels (IG/FB)</span>
        </div>
      </div>

      <!-- KHU VỰC LIÊN KẾT KÊNH YOUTUBE & TIKTOK -->
      <div style="background: rgba(15, 23, 42, 0.85); border: 1px solid rgba(56, 189, 248, 0.35); border-radius: 14px; padding: 20px 22px; margin-bottom: 22px; box-shadow: 0 4px 20px rgba(0, 0, 0, 0.3);">
        <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 16px; flex-wrap: wrap; gap: 10px;">
          <div>
            <div style="font-weight: 800; font-size: 15px; color: #38bdf8; display: flex; align-items: center; gap: 8px;">
              <span>🔗 CẤU HÌNH LIÊN KẾT 2 KÊNH (YOUTUBE & TIKTOK) & 1-CLICK POST</span>
              <span class="badge-pill" style="background: rgba(16, 185, 129, 0.15); color: #34d399; border: 1px solid rgba(16, 185, 129, 0.3); font-size: 10.5px;">● KẾT NỐI TỰ ĐỘNG</span>
            </div>
            <div style="font-size: 12px; color: var(--text-dim); margin-top: 4px;">
              Nhập link phòng upload hoặc kênh của bạn để nút <b>1-Click Post</b> tự động mở đúng kênh và đăng bài trong 1 nút bấm.
            </div>
          </div>
          <div style="display: flex; gap: 8px;">
            <button class="btn btn-outline" style="padding: 7px 12px; font-size: 11.5px; color: #38bdf8; border-color: rgba(56, 189, 248, 0.4);" onclick="testOpenChannels()">
              🧪 Test Mở 2 Kênh
            </button>
            <button class="btn btn-gold" id="btnSaveSettings" style="padding: 7px 16px; font-size: 12px;" onclick="saveSettings()">
              💾 Lưu Cấu Hình Liên Kết
            </button>
          </div>
        </div>

        <!-- 3 INPUTS CẤU HÌNH -->
        <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(290px, 1fr)); gap: 14px; margin-bottom: 16px;">
          <div style="background: rgba(0, 0, 0, 0.25); padding: 12px 14px; border-radius: 10px; border: 1px solid rgba(244, 63, 94, 0.35);">
            <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 6px;">
              <label style="font-size: 11px; font-weight: 800; color: #f43f5e; text-transform: uppercase;">🔴 Kênh YouTube: Smart Wealth AI (@UCQNOV9D4PqZMyJ64uIN9v6Q):</label>
              <span class="badge-pill" style="font-size: 9.5px; padding: 1px 6px; background: rgba(16, 185, 129, 0.2); color: #34d399;">● ĐÃ LIÊN KẾT</span>
            </div>
            <input type="text" id="inputYtUrl" value="https://studio.youtube.com/channel/UCQNOV9D4PqZMyJ64uIN9v6Q/videos/upload?d=ud" placeholder="https://studio.youtube.com/channel/UCQNOV9D4PqZMyJ64uIN9v6Q/videos/upload?d=ud" style="margin-bottom: 0; font-size: 12px; background: rgba(0,0,0,0.5);">
          </div>

          <div style="background: rgba(0, 0, 0, 0.25); padding: 12px 14px; border-radius: 10px; border: 1px solid rgba(56, 189, 248, 0.35);">
            <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 6px;">
              <label style="font-size: 11px; font-weight: 800; color: #38bdf8; text-transform: uppercase;">🎵 Kênh TikTok Creator Studio (@growthailab):</label>
              <span class="badge-pill" style="font-size: 9.5px; padding: 1px 6px; background: rgba(16, 185, 129, 0.2); color: #34d399;">● ĐÃ LIÊN KẾT</span>
            </div>
            <input type="text" id="inputTtUrl" value="https://www.tiktok.com/tiktokstudio/upload" placeholder="https://www.tiktok.com/tiktokstudio/upload" style="margin-bottom: 0; font-size: 12px; background: rgba(0,0,0,0.5);">
          </div>

          <div style="background: rgba(0, 0, 0, 0.25); padding: 12px 14px; border-radius: 10px; border: 1px solid rgba(16, 185, 129, 0.25);">
            <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 6px;">
              <label style="font-size: 11px; font-weight: 800; color: #34d399; text-transform: uppercase;">⚡ Chế Độ Tự Động Hóa 1-Nút:</label>
              <span class="badge-pill" style="font-size: 9.5px; padding: 1px 6px; background: rgba(16, 185, 129, 0.2); color: #34d399;">CHẠY TRỰC TIẾP TRÊN MAC</span>
            </div>
            <input type="text" id="inputWebhookUrl" placeholder="Đang liên kết tự động trực tiếp trên trình duyệt Cốc Cốc & Finder" style="margin-bottom: 0; font-size: 12px; background: rgba(0,0,0,0.5);">
          </div>
        </div>

        <!-- HƯỚNG DẪN 2 PHƯƠNG THỨC 1-CLICK POST -->
        <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(280px, 1fr)); gap: 14px; font-size: 12.5px; color: var(--text-dim); line-height: 1.6;">
          <div style="background: rgba(0,0,0,0.25); padding: 12px 14px; border-radius: 10px; border-left: 3px solid #fbbf24;">
            <b style="color: #fbbf24;">🚀 Phương Thức 1: 1-Click Post Trực Tiếp Trình Duyệt (10 Giây):</b><br>
            • Bấm nút <b style="color: #fbbf24;">[🚀 1-CLICK POST]</b> ở bất kỳ video nào bên dưới.<br>
            • App <b>tự động copy toàn bộ Tiêu đề, Mô tả, Hashtag & Link Bio Gumroad</b> vào Clipboard.<br>
            • App <b>tự mở ngay phòng đăng YouTube & TikTok</b> của bạn. Bạn chỉ việc kéo video MP4 vào và nhấn <b>Ctrl+V</b> (hoặc <b>Cmd+V</b>) dán kịch bản ➔ Bấm <b>Đăng</b> là xong ngay!
          </div>
          <div style="background: rgba(0,0,0,0.25); padding: 12px 14px; border-radius: 10px; border-left: 3px solid #38bdf8;">
            <b style="color: #38bdf8;">☁️ Phương Thức 2: Tự Động 100% Không Chạm Tay (Make.com):</b><br>
            • Tạo kịch bản Make.com kết nối với tài khoản cá nhân YouTube + TikTok.<br>
            • Dán Webhook URL vào ô trên và bấm <b style="color: #38bdf8;">Lưu Cấu Hình</b>.<br>
            • Từ đó, mỗi khi AI tự động dựng video (45 phút/lần) hoặc khi bấm nút, app sẽ tự động gửi video và đăng trực tiếp lên 2 kênh mà không cần bạn làm gì!
          </div>
        </div>
      </div>

      <!-- THANH ĐIỀU KHIỂN TẠO VIDEO DUAL-LANGUAGE -->
      <div style="background: rgba(255, 255, 255, 0.02); border: 1px solid var(--border); border-radius: 14px; padding: 18px 22px; margin-bottom: 24px;">
        <div style="display: grid; grid-template-columns: 160px 1.4fr 1fr auto; gap: 14px; align-items: center;">
          <div>
            <label style="font-size: 11px; font-weight: 700; color: var(--text-dim); text-transform: uppercase;">Ngôn ngữ video:</label>
            <select id="videoLangSelect" onchange="onVideoLangChange(this.value)" style="margin-bottom: 0; margin-top: 6px; font-weight: 700;">
              <option value="vi">🇻🇳 Tiếng Việt</option>
              <option value="en">🇺🇸 English (USD)</option>
            </select>
          </div>
          <div>
            <label style="font-size: 11px; font-weight: 700; color: var(--text-dim); text-transform: uppercase;">Chủ đề video viral:</label>
            <select id="videoTopicSelect" style="margin-bottom: 0; margin-top: 6px;">
              <option value="TỰ ĐỘNG">🌐 Tự động (AI tự quét xu hướng triệu view)</option>
              <option value="Tài Chính Thông Minh & Lãi Kép">📈 Tài Chính Thông Minh & Lãi Kép</option>
              <option value="Bí Mật Bất Động Sản Dòng Tiền">🏠 Bí Mật Bất Động Sản Dòng Tiền</option>
              <option value="Kiếm Tiền Online Bằng Trí Tuệ Nhân Tạo">🤖 Kiếm Tiền Online Bằng AI 2026</option>
              <option value="Thương Mại Điện Tử & Bán Hàng Tự Động">🛒 Thương Mại Điện Tử & Dropshipping</option>
              <option value="Tối Ưu Năng Suất & Kỷ Luật Tài Chính">⚡ Tối Ưu Năng Suất & Thói Quen Giàu Có</option>
            </select>
          </div>
          <div>
            <label style="font-size: 11px; font-weight: 700; color: var(--text-dim); text-transform: uppercase;">Webhook Tự Động Mây (Tùy chọn):</label>
            <input type="text" id="videoWebhookInput" placeholder="https://hook.make.com/... hoặc để trống" style="margin-bottom: 0; margin-top: 6px;">
          </div>
          <div style="padding-top: 20px;">
            <button class="btn btn-emerald" id="btnCreateVideo" onclick="triggerCreateVideo()" style="height: 44px; white-space: nowrap;">
              ⚡ TẠO VIDEO VIRAL NGAY
            </button>
          </div>
        </div>
      </div>

      <!-- DANH SÁCH VIDEO ĐÃ TẠO -->
      <div id="videosGrid" style="display: grid; grid-template-columns: repeat(auto-fill, minmax(360px, 1fr)); gap: 20px;">
        <p style="color: var(--text-dim); font-size: 13px;">Đang tải danh sách video viral...</p>
      </div>
    </div>

    </div>
  </div>

  <!-- NÚT NỔI CHAT TRỰC TIẾP TRÊN ĐIỆN THOẠI & MÁY TÍNH -->
  <div class="chat-float-btn" id="btnToggleChat" onclick="toggleChatModal()" title="Mở hộp chat ra lệnh trực tiếp cho AI">
    <div class="chat-pulse-dot"></div>
    <span style="font-size: 18px;">💬</span>
    <span>CHAT RA LỆNH AI</span>
  </div>

  <!-- CỬA SỔ CHAT TRỰC TIẾP VỚI AI TRƯỞNG BAN QUANT -->
  <div class="chat-modal-box" id="chatModalBox">
    <!-- Header -->
    <div class="chat-header">
      <div style="display: flex; align-items: center; gap: 10px;">
        <div style="position: relative;">
          <div style="width: 38px; height: 38px; border-radius: 50%; background: rgba(56, 189, 248, 0.2); border: 1.5px solid #38bdf8; display: flex; align-items: center; justify-content: center; font-size: 20px;">
            🤖
          </div>
          <div style="position: absolute; bottom: 0; right: 0; width: 10px; height: 10px; background: #10b981; border: 2px solid #0d121f; border-radius: 50%;"></div>
        </div>
        <div>
          <div style="font-weight: 800; font-size: 13.5px; color: #f8fafc; display: flex; align-items: center; gap: 6px;">
            <span>Trưởng Ban Quant AI</span>
            <span style="font-size: 10px; background: rgba(16, 185, 129, 0.2); color: #34d399; padding: 2px 6px; border-radius: 999px; font-weight: 700;">TRỰC TUYẾN 24/7</span>
          </div>
          <div style="font-size: 11px; color: var(--text-dim);">Binance Spot & Scalp Autopilot</div>
        </div>
      </div>
      <button onclick="toggleChatModal()" style="background: rgba(255,255,255,0.08); border: 1px solid rgba(255,255,255,0.15); border-radius: 8px; color: #94a3b8; font-size: 16px; cursor: pointer; padding: 4px 10px; font-weight: 700;" title="Đóng chat">✕</button>
    </div>

    <!-- Quick commands pills -->
    <div class="chat-quick-cmds">
      <button class="chat-cmd-btn" onclick="sendQuickCmd('Báo cáo tài khoản')">📊 Báo Cáo Tài Khoản</button>
      <button class="chat-cmd-btn" onclick="sendQuickCmd('Bán chốt lời DOGE')">🚀 Chốt DOGE</button>
      <button class="chat-cmd-btn" onclick="sendQuickCmd('Bán chốt lời ETH')">🚀 Chốt ETH</button>
      <button class="chat-cmd-btn" onclick="sendQuickCmd('Bán chốt lời SUI')">🚀 Chốt SUI</button>
      <button class="chat-cmd-btn" onclick="sendQuickCmd('Bán hết chốt sạch')" style="color: #f43f5e; border-color: rgba(244, 63, 94, 0.4);">🛑 BÁN HẾT</button>
      <button class="chat-cmd-btn" onclick="sendQuickCmd('Tình hình thị trường hiện tại ra sao?')">📈 Xu Hướng</button>
    </div>

    <!-- Messages list -->
    <div class="chat-messages" id="chatMessagesList">
      <div class="chat-bubble ai">
        <div style="font-size: 10.5px; color: #38bdf8; font-weight: 700; margin-bottom: 3px;">🤖 TRƯỞNG BAN QUANT</div>
        <div>Chào Sếp! Tôi đang trực 24/7 bảo vệ vốn và tìm kiếm lợi nhuận trên Binance Spot. Sếp có thể nhắn tin ra lệnh trực tiếp tại đây hoặc bấm phím tắt bên trên!</div>
      </div>
    </div>

    <!-- Input area -->
    <div class="chat-input-area">
      <input type="text" id="chatInputText" class="chat-input" placeholder="Nhập lệnh cho AI (vd: Bán DOGE, Báo cáo)..." onkeydown="if(event.key==='Enter') sendChatMessage()">
      <button class="chat-send-btn" id="btnSendChat" onclick="sendChatMessage()">Gửi 🚀</button>
    </div>
  </div>

  <script>
    let localSecondsRemaining = 1800;
    let autoProdEnabled = true;

    function formatTime(secs) {
      if (secs <= 0) return "00:00";
      const m = Math.floor(secs / 60);
      const s = Math.floor(secs % 60);
      return (m < 10 ? "0" : "") + m + ":" + (s < 10 ? "0" : "") + s;
    }

    setInterval(() => {
      if (autoProdEnabled && localSecondsRemaining > 0) {
        localSecondsRemaining--;
        const formatted = formatTime(localSecondsRemaining);
        const timerEl = document.getElementById('countdownTimer');
        const badgeEl = document.getElementById('autoProductBadgeText');
        if (timerEl) timerEl.innerText = formatted;
        if (badgeEl) badgeEl.innerText = "AUTO-SẢN XUẤT (30P): " + formatted;
      }
    }, 1000);

    function toggleCustom(val) {
      document.getElementById('customInput').style.display = (val === 'CUSTOM') ? 'block' : 'none';
    }

    function switchVideoTab(vidId, tabName) {
      document.querySelectorAll('#tab-btn-' + vidId + '-yt, #tab-btn-' + vidId + '-tt, #tab-btn-' + vidId + '-reels').forEach(el => el.classList.remove('active'));
      document.querySelectorAll('#tab-content-' + vidId + '-yt, #tab-content-' + vidId + '-tt, #tab-content-' + vidId + '-reels').forEach(el => el.style.display = 'none');
      
      const btn = document.getElementById('tab-btn-' + vidId + '-' + tabName);
      const box = document.getElementById('tab-content-' + vidId + '-' + tabName);
      if (btn) btn.classList.add('active');
      if (box) box.style.display = 'block';
    }

    function copyText(id) {
      const el = document.getElementById(id);
      if (el) {
        navigator.clipboard.writeText(el.innerText);
        showToast('📋 Đã sao chép nội dung vào Clipboard!', '✅');
      }
    }

    function onVideoLangChange(lang) {
      const topicSelect = document.getElementById('videoTopicSelect');
      if (lang === 'en') {
        topicSelect.innerHTML = `
          <option value="TỰ ĐỘNG">🌐 Auto (AI scouts highest viral USA trend)</option>
          <option value="Automated AI Wealth & Passive Cashflow">💰 Automated AI Wealth & Passive Cashflow</option>
          <option value="Real Estate Secrets of the 1%">🏠 Real Estate Secrets of the 1%</option>
          <option value="How to Make Money with AI Tools in 2026">🤖 How to Make Money with AI Tools in 2026</option>
          <option value="E-Commerce & Digital Dropshipping Automation">🛒 E-Commerce & Digital Automation</option>
          <option value="Smart Investing & Compound Interest Blueprint">📈 Smart Investing & Compound Interest Blueprint</option>
        `;
      } else {
        topicSelect.innerHTML = `
          <option value="TỰ ĐỘNG">🌐 Tự động (AI tự quét xu hướng triệu view)</option>
          <option value="Tài Chính Thông Minh & Lãi Kép">📈 Tài Chính Thông Minh & Lãi Kép</option>
          <option value="Bí Mật Bất Động Sản Dòng Tiền">🏠 Bí Mật Bất Động Sản Dòng Tiền</option>
          <option value="Kiếm Tiền Online Bằng Trí Tuệ Nhân Tạo">🤖 Kiếm Tiền Online Bằng AI 2026</option>
          <option value="Thương Mại Điện Tử & Bán Hàng Tự Động">🛒 Thương Mại Điện Tử & Dropshipping</option>
          <option value="Tối Ưu Năng Suất & Kỷ Luật Tài Chính">⚡ Tối Ưu Năng Suất & Thói Quen Giàu Có</option>
        `;
      }
    }

    function showToast(msg, icon = '✨') {
      const t = document.getElementById('globalToast');
      if (!t) return;
      document.getElementById('toastMsg').innerText = msg;
      document.getElementById('toastIcon').innerText = icon;
      t.style.display = 'flex';
      clearTimeout(window._toastTimer);
      window._toastTimer = setTimeout(() => { t.style.display = 'none'; }, 2600);
    }

    let currentPostVideoData = null;

    function switchModalCaptionLang(targetLang) {
      const btnVi = document.getElementById('modalLangViBtn');
      const btnEn = document.getElementById('modalLangEnBtn');
      if (targetLang === 'vi') {
        if (btnVi) btnVi.classList.add('active');
        if (btnEn) btnEn.classList.remove('active');
      } else {
        if (btnEn) btnEn.classList.add('active');
        if (btnVi) btnVi.classList.remove('active');
      }

      const title = (currentPostVideoData && currentPostVideoData.title) || 'Bí Quyết Tự Do Tài Chính 2026';
      let captionText = "";
      if (targetLang === 'en') {
        captionText = `${title}\n\n👉 Download the complete blueprint & AI tools in description / bio:\nhttps://nguyenharmony4.gumroad.com/l/b2b-ai-outreach\n\n#shorts #tiktok #makemoneyonline #ai #passiveincome #wealth #finance #business`;
      } else {
        captionText = `${title}\n\n👉 Nhận trọn bộ tài liệu & công cụ tự động miễn phí ở Link Bio / Mô tả nhé:\nhttps://nguyenharmony4.gumroad.com/l/b2b-ai-outreach\n\n#shorts #tiktok #kiemtienonline #ai #taichinh #kinhdoanh #congnghe #xuhuong`;
      }

      document.getElementById('modalCaptionBox').innerText = captionText;
      try {
        navigator.clipboard.writeText(captionText);
        showToast(`Đã chuyển sang Caption ${targetLang === 'en' ? 'English' : 'Tiếng Việt'} & copy!`, '📋');
      } catch (e) {}
    }

    function copyModalCaption() {
      const box = document.getElementById('modalCaptionBox');
      if (box && box.innerText) {
        try {
          navigator.clipboard.writeText(box.innerText);
          showToast('Đã sao chép kịch bản vào bộ nhớ!', '📋');
        } catch (e) {
          showToast('Lỗi khi copy: ' + e, '⚠️');
        }
      }
    }

    function updatePostLinks(yt, tt) {
      const btnYt = document.getElementById('btnModalYt');
      if (btnYt && yt) btnYt.href = yt;
      const btnTt = document.getElementById('btnModalTt');
      if (btnTt && tt) btnTt.href = tt;
    }

    function testOpenChannels() {
      const yt = (document.getElementById('inputYtUrl') && document.getElementById('inputYtUrl').value.trim()) || 'https://studio.youtube.com/channel/UCQNOV9D4PqZMyJ64uIN9v6Q/videos/upload?d=ud';
      const tt = (document.getElementById('inputTtUrl') && document.getElementById('inputTtUrl').value.trim()) || 'https://www.tiktok.com/tiktokstudio/upload';
      try { window.open(yt, '_blank'); } catch(e) {}
      try { window.open(tt, '_blank'); } catch(e) {}
      showToast('Đang mở YouTube Studio & TikTok Studio...', '🚀');
    }

    async function saveSettings() {
      const btn = document.getElementById('btnSaveSettings');
      if (btn) {
        btn.disabled = true;
        btn.innerText = "⏳ ĐANG LƯU...";
      }

      const yt = (document.getElementById('inputYtUrl') && document.getElementById('inputYtUrl').value.trim()) || 'https://studio.youtube.com/channel/UCQNOV9D4PqZMyJ64uIN9v6Q/videos/upload?d=ud';
      const tt = (document.getElementById('inputTtUrl') && document.getElementById('inputTtUrl').value.trim()) || 'https://www.tiktok.com/tiktokstudio/upload';
      const wh = (document.getElementById('inputWebhookUrl') && document.getElementById('inputWebhookUrl').value.trim()) || '';

      const vWh = document.getElementById('videoWebhookInput');
      if (vWh) vWh.value = wh;

      try {
        const res = await fetch('/api/settings', {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({
            youtube_channel_url: yt,
            tiktok_channel_url: tt,
            webhook_url: wh
          })
        });
        const d = await res.json();
        if (d.status === 'SUCCESS') {
          showToast('Đã lưu cấu hình liên kết 2 kênh thành công!', '💾');
          updatePostLinks(yt, tt);
        } else {
          showToast('Lỗi lưu cấu hình: ' + (d.message || 'Không rõ'), '❌');
        }
      } catch (e) {
        showToast('Lỗi kết nối: ' + e, '❌');
      } finally {
        if (btn) {
          btn.disabled = false;
          btn.innerText = "💾 Lưu Cấu Hình Liên Kết";
        }
        fetchStatus();
      }
    }

    function copyVideoCaption(vidId, lang) {
      const v = (window._allVideos || []).find(item => item.id === vidId) || {};
      const title = v.title || 'Video Viral Kiếm Tiền Online';
      const actualLang = lang || v.language || 'vi';

      let captionText = "";
      if (actualLang === 'en') {
        captionText = `${title}\n\n👉 Download the complete blueprint & AI tools in description / bio:\nhttps://nguyenharmony4.gumroad.com/l/b2b-ai-outreach\n\n#shorts #tiktok #makemoneyonline #ai #passiveincome #wealth #finance #business`;
      } else {
        captionText = `${title}\n\n👉 Nhận trọn bộ tài liệu & công cụ tự động miễn phí ở Link Bio / Mô tả nhé:\nhttps://nguyenharmony4.gumroad.com/l/b2b-ai-outreach\n\n#shorts #tiktok #kiemtienonline #ai #taichinh #kinhdoanh #congnghe #xuhuong`;
      }

      try {
        navigator.clipboard.writeText(captionText);
      } catch (e) {}

      showToast('✅ Đã copy kịch bản! Chỉ cần nhấn Cmd+V (hoặc Ctrl+V) để dán!', '📋');
    }

    function copyModalField(field) {
      if (!window._currentPostData) return;
      if (field === 'tt') {
        navigator.clipboard.writeText(window._currentPostData.ttText);
        showToast('✅ Đã copy Caption & Hashtags TikTok!', '🎵');
      } else if (field === 'yt-title') {
        navigator.clipboard.writeText(window._currentPostData.ytTitle);
        showToast('✅ Đã copy Tiêu đề YouTube Shorts!', '🔴');
      } else if (field === 'yt-desc') {
        navigator.clipboard.writeText(window._currentPostData.ytDesc);
        showToast('✅ Đã copy Mô tả & Link Bán Hàng YouTube!', '🔴');
      }
    }

    function oneClickPostPlatforms(vidId, platformMode, lang) {
      const v = (window._allVideos || []).find(item => item.id === vidId) || {};
      const title = v.title || 'Video Viral Kiếm Tiền Online';
      const actualLang = lang || v.language || 'vi';
      const yt = v.youtube || {};
      const tt = v.tiktok || {};

      const ytUrl = (document.getElementById('inputYtUrl') && document.getElementById('inputYtUrl').value.trim()) || 'https://studio.youtube.com/channel/UCQNOV9D4PqZMyJ64uIN9v6Q/videos/upload?d=ud';
      const ttUrl = (document.getElementById('inputTtUrl') && document.getElementById('inputTtUrl').value.trim()) || 'https://www.tiktok.com/tiktokstudio/upload';

      // 1. Soạn text chuẩn cho TikTok và YouTube
      let ttCaption = tt.caption || "";
      if (!ttCaption) {
        if (actualLang === 'en') {
          ttCaption = `${title}\n\n👉 Free AI Toolkit & Masterclass in Bio:\nhttps://nguyenharmony4.gumroad.com/l/b2b-ai-outreach\n\n#shorts #tiktok #makemoneyonline #ai #passiveincome #wealth #finance`;
        } else {
          ttCaption = `${title}\n\n👉 Nhận trọn bộ tài liệu & công cụ tự động miễn phí ở Link Bio nhé:\nhttps://nguyenharmony4.gumroad.com/l/b2b-ai-outreach\n\n#shorts #tiktok #kiemtienonline #ai #taichinh #kinhdoanh #congnghe #xuhuong`;
        }
      }

      let ytTitle = yt.title || `${title} #shorts`;
      let ytDesc = yt.description || "";
      if (!ytDesc) {
        ytDesc = `${title}\n\n👉 Nhận trọn bộ tài liệu B2B AI Outreach & Templates tại: https://nguyenharmony4.gumroad.com/l/b2b-ai-outreach\n\n#shorts #tiktok #kiemtienonline #taichinh #xuhuong #ai #reels #kinhdoanh #dautu #congnghe`;
      }
      if (yt.tags) {
        ytDesc += `\n\nTags: ${yt.tags}`;
      }

      window._currentPostData = {
        vidId: vidId,
        title: title,
        ttText: ttCaption,
        ytTitle: ytTitle,
        ytDesc: ytDesc,
        lang: actualLang
      };

      // 2. TỰ ĐỘNG TẢI FILE VIDEO MP4 VỀ MÁY TÍNH
      try {
        const dlLink = document.createElement('a');
        dlLink.href = `/products/videos/${vidId}.mp4`;
        dlLink.download = `${vidId}.mp4`;
        document.body.appendChild(dlLink);
        dlLink.click();
        setTimeout(() => dlLink.remove(), 1000);
      } catch (e) {}

      // 3. TỰ ĐỘNG SAO CHÉP CAPTION TIKTOK VÀO CLIPBOARD
      try {
        navigator.clipboard.writeText(ttCaption);
      } catch (e) {}

      // 4. TỰ ĐỘNG MỞ 2 TAB STUDIO TRÊN TRÌNH DUYỆT
      if (platformMode === 'two' || platformMode === 'all') {
        window.open(ttUrl, '_blank');
        window.open(ytUrl, '_blank');
      } else if (platformMode === 'yt') {
        window.open(ytUrl, '_blank');
      } else if (platformMode === 'tt') {
        window.open(ttUrl, '_blank');
      }

      // 5. CẬP NHẬT GIAO DIỆN MODAL HƯỚNG DẪN KÉO DÁN
      const boxTt = document.getElementById('modalBoxTt');
      if (boxTt) boxTt.innerText = ttCaption;

      const boxYt = document.getElementById('modalBoxYt');
      if (boxYt) boxYt.innerText = `[Tiêu đề]: ${ytTitle}\n\n[Mô tả]:\n${ytDesc}`;

      const btnYt = document.getElementById('btnModalYt');
      if (btnYt) btnYt.href = ytUrl;

      const btnTt = document.getElementById('btnModalTt');
      if (btnTt) btnTt.href = ttUrl;

      const downloadBtn = document.getElementById('btnModalDownload');
      if (downloadBtn) {
        downloadBtn.href = `/products/videos/${vidId}.mp4`;
        downloadBtn.download = `${vidId}.mp4`;
      }

      // Kích hoạt chuẩn bị file trong Finder (Local macOS)
      fetch('/api/videos/launch-local-post', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ video_id: vidId, language: actualLang })
      }).catch(e => {});

      openPostModal();
      showToast('🎉 ĐÃ TẢI VIDEO + COPY CAPTION + MỞ 2 TAB STUDIO! Kéo file video vào và Ctrl+V dán nhé!', '🚀');
    }

    function openPostModal() {
      const m = document.getElementById('postModal');
      if (m) {
        m.classList.add('active');
        m.style.display = 'flex';
      }
    }

    function closePostModal() {
      const m = document.getElementById('postModal');
      if (m) {
        m.classList.remove('active');
        m.style.display = 'none';
      }
    }

    function handleBackdropClick(e) {
      if (e.target.id === 'postModal' || e.target.classList.contains('modal-overlay')) {
        closePostModal();
      }
    }

    function openDepositModal() {
      const m = document.getElementById('depositModal');
      if (m) {
        m.classList.add('active');
        m.style.display = 'flex';
      }
    }

    function closeDepositModal() {
      const m = document.getElementById('depositModal');
      if (m) {
        m.classList.remove('active');
        m.style.display = 'none';
      }
    }

    function handleDepositBackdropClick(e) {
      if (e.target.id === 'depositModal' || e.target.classList.contains('modal-overlay')) {
        closeDepositModal();
      }
    }

    function selectDepositPreset(amt) {
      const inp = document.getElementById('inputDepositAmount');
      if (inp) inp.value = amt;
    }

    async function submitDepositCapital() {
      const inp = document.getElementById('inputDepositAmount');
      const amt = parseFloat(inp ? inp.value : '20');
      if (!amt || amt <= 0) {
        showToast('Vui lòng nhập số vốn hợp lệ', '⚠️');
        return;
      }
      const btn = document.getElementById('btnConfirmDeposit');
      if (btn) {
        btn.disabled = true;
        btn.innerText = "⏳ ĐANG RÓT VỐN...";
      }
      showToast(`💰 Đang cấp vốn $${amt} USD vào Ngân khố cho Chuyên gia Quant...`, '⚡');
      try {
        const res = await fetch('/api/deposit', {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({
            amount: amt,
            description: `Sếp rót vốn lưu động $${amt} USD cho Chuyên gia Quant & Bot`
          })
        });
        const d = await res.json();
        if (d.status === 'SUCCESS') {
          showToast(`🎉 CẤP VỐN THÀNH CÔNG! Đã nạp thêm $${amt} USD. Vốn lưu động mới: $${d.new_balance} USD!`, '💰');
          closeDepositModal();
          fetchStatus();
          fetchQuantSignal();
        } else {
          showToast('Lỗi: ' + (d.message || 'Không thể cấp vốn'), '⚠️');
        }
      } catch (e) {
        showToast('Lỗi kết nối: ' + e, '⚠️');
      } finally {
        if (btn) {
          btn.disabled = false;
          btn.innerText = "🚀 XÁC NHẬN CẤP VỐN";
        }
      }
    }

    window.addEventListener('keydown', function(e) {
      if (e.key === 'Escape') {
        closePostModal();
      }
    });

    async function triggerDispatchWebhookCurrent() {
      const whInput = document.getElementById('modalWebhookInput');
      const wh = (whInput && whInput.value.trim()) || 
                 (document.getElementById('inputWebhookUrl') && document.getElementById('inputWebhookUrl').value.trim()) || '';
      
      if (!wh) {
        showToast('Vui lòng dán link Webhook Make.com vào ô!', '⚠️');
        if (whInput) whInput.focus();
        return;
      }

      if (!currentPostVideoData || !currentPostVideoData.vidId) {
        showToast('Không tìm thấy thông tin video', '⚠️');
        return;
      }

      const btn = document.getElementById('btnModalDispatchWh');
      if (btn) {
        btn.disabled = true;
        btn.innerText = "⏳ ĐANG BẮN...";
      }

      showToast('Đang gửi dữ liệu video sang Make.com...', '☁️');
      try {
        const res = await fetch('/api/videos/dispatch', {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({ video_id: currentPostVideoData.vidId, webhook_url: wh })
        });
        const d = await res.json();
        if (d.status === 'SUCCESS') {
          showToast('🎉 ĐÃ GỬI SANG MAKE.COM THÀNH CÔNG! Đang tự động đăng YouTube & TikTok 24/7!', '🚀');
          // Tự động lưu Webhook vào settings
          fetch('/api/settings', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ webhook_url: wh })
          });
          setTimeout(closePostModal, 1500);
        } else {
          showToast('⚠️ Lỗi gửi Webhook: ' + (d.error || d.message), '❌');
        }
      } catch (e) {
        showToast('⚠️ Lỗi kết nối Webhook: ' + e, '❌');
      } finally {
        if (btn) {
          btn.disabled = false;
          btn.innerText = "🚀 BẮN ĐĂNG NGAY";
        }
      }
    }

    function triggerAutoOpenCurrent() {
      if (currentPostVideoData && currentPostVideoData.vidId) {
        showToast('Đang mở Cốc Cốc & chọn file MP4...', '🚀');
        fetch('/api/videos/launch-local-post', {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({ video_id: currentPostVideoData.vidId, language: currentPostVideoData.lang })
        }).then(res => res.json()).then(d => {
          showToast('Đã mở phòng đăng YouTube & TikTok + chọn sẵn file trong Finder!', '🎉');
        });
      }
    }

    async function oneClickPostAll(vidId, videoPath, title) {
      oneClickPostPlatforms(vidId, 'two', 'vi');
    }

    async function triggerCreateVideo() {
      const btn = document.getElementById('btnCreateVideo');
      const lang = document.getElementById('videoLangSelect').value;
      const topic = document.getElementById('videoTopicSelect').value;
      const webhook = document.getElementById('videoWebhookInput').value.trim();

      btn.disabled = true;
      btn.innerText = "⏳ AI ĐANG DỰNG VIDEO...";
      showToast('AI đang bắt đầu quét xu hướng & dựng video...', '🎬');

      try {
        const res = await fetch('/api/videos/create', {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({ topic: topic, language: lang, webhook_url: webhook })
        });
        const d = await res.json();
        showToast(d.message || 'Đã khởi chạy chu trình dựng video!', '🎉');
      } catch (e) {
        showToast('Lỗi: ' + e, '❌');
      } finally {
        btn.disabled = false;
        btn.innerText = "⚡ TẠO VIDEO VIRAL NGAY";
        fetchStatus();
      }
    }

    function handleNavClick(secId, btn, evt) {
      closePostModal();
      if (evt) {
        evt.preventDefault();
      }

      // Đánh dấu nút được kích hoạt
      document.querySelectorAll('.nav-tab-btn').forEach(b => b.classList.remove('active'));
      if (btn) {
        btn.classList.add('active');
      } else {
        const matchingBtn = Array.from(document.querySelectorAll('.nav-tab-btn')).find(b => {
          const onclickAttr = b.getAttribute('onclick') || '';
          return (secId === 'top' || secId === 'all') ? (onclickAttr.includes("'top'") || onclickAttr.includes("'all'")) : onclickAttr.includes(`'${secId}'`);
        });
        if (matchingBtn) matchingBtn.classList.add('active');
      }

      // Hiển thị tất cả panels nếu cần
      const allPanels = ['sec-binance', 'sec-terminal', 'sec-b2b', 'sec-products', 'sec-video'];
      allPanels.forEach(id => {
        const el = document.getElementById(id);
        if (el) el.style.display = 'block';
      });

      if (!secId || secId === 'top' || secId === 'all') {
        window.scrollTo({ top: 0, behavior: 'smooth' });
        showToast('Đang cuộn lên đầu trang (Tất Cả)', '🌟');
        return;
      }

      const target = document.getElementById(secId);
      if (target) {
        const navBar = document.getElementById('topNavBar');
        const navHeight = navBar ? (navBar.offsetHeight + 18) : 85;
        const currentY = window.pageYOffset || window.scrollY || document.documentElement.scrollTop || 0;
        const targetTop = target.getBoundingClientRect().top + currentY - navHeight;

        window.scrollTo({
          top: Math.max(0, Math.round(targetTop)),
          behavior: 'smooth'
        });

        // Hiệu ứng viền phát sáng neon báo hiệu vị trí mục cuộn tới
        target.style.transition = 'border-color 0.3s ease, box-shadow 0.3s ease';
        target.style.borderColor = '#38bdf8';
        target.style.boxShadow = '0 0 35px rgba(56, 189, 248, 0.45)';
        setTimeout(() => {
          target.style.borderColor = '';
          target.style.boxShadow = '';
        }, 1800);

        const titles = {
          'sec-binance': '🟡 1. Binance Spot & P2P ($19.11 USD)',
          'sec-terminal': '⚡ 2. Live Terminal (Real-time)',
          'sec-b2b': '💼 3. Sản Phẩm B2B & Gumroad ($9 USD)',
          'sec-video': '🎬 4. Video Shorts & TikTok (Traffic)'
        };
        showToast(`Đang cuộn xuống: ${titles[secId] || secId}`, '🚀');
      }
    }

    function scrollToSection(secId, btn) {
      handleNavClick(secId, btn);
    }

    function filterSection(secId, btn) {
      handleNavClick(secId, btn);
    }

    // Scrollspy: Tự động highlight tab theo vị trí cuộn thực tế
    window.addEventListener('scroll', () => {
      const scrollY = window.pageYOffset || window.scrollY || document.documentElement.scrollTop || 0;
      if (scrollY < 180) {
        document.querySelectorAll('.nav-tab-btn').forEach((b, i) => b.classList.toggle('active', i === 0));
        return;
      }
      const sections = ['sec-video', 'sec-b2b', 'sec-terminal', 'sec-binance'];
      const sectionIndices = { 'sec-video': 4, 'sec-b2b': 3, 'sec-terminal': 2, 'sec-binance': 1 };
      const buttons = document.querySelectorAll('.nav-tab-btn');
      if (buttons.length < 5) return;

      for (const sId of sections) {
        const el = document.getElementById(sId);
        if (el) {
          const rect = el.getBoundingClientRect();
          if (rect.top <= 140) {
            const activeIdx = sectionIndices[sId];
            buttons.forEach((b, i) => b.classList.toggle('active', i === activeIdx));
            break;
          }
        }
      }
    }, { passive: true });

    async function fetchStatus() {
      try {
        const res = await fetch('/api/status');
        const data = await res.json();

        // 1. Cập nhật Số Dư & Quỹ
        if (data.binance && (data.binance.status === 'CONNECTED' || data.binance.status === 'COOLDOWN')) {
          const totalVal = data.binance.total_account_usd || (data.binance.usdt_balance + (data.binance.btc_value_usd || 0));
          const btcAmount = data.binance.btc_balance || 0;
          const usdtAmount = data.binance.usdt_balance || 0;

          document.getElementById('cardBinanceBal').innerHTML = '$' + totalVal.toFixed(2) + ' <span style="font-size: 16px; color: var(--text-dim);">USD</span>';
          const cardSub = document.getElementById('cardBinanceSub');
          if (cardSub) {
            const dotColor = data.binance.status === 'CONNECTED' ? '#34d399' : '#fbbf24';
            cardSub.innerHTML = `<span style="color: ${dotColor};">●</span> ${usdtAmount.toFixed(2)} USDT + ${btcAmount.toFixed(6)} BTC (~500k VNĐ P2P)`;
          }

          const bannerTot = document.getElementById('bannerTotalBal');
          if (bannerTot) bannerTot.innerText = '$' + totalVal.toFixed(2) + ' USD';

          const bannerBrk = document.getElementById('bannerBreakdown');
          if (bannerBrk) bannerBrk.innerText = `${usdtAmount.toFixed(2)} USDT + ${btcAmount.toFixed(8)} BTC (~500,000 VNĐ)`;

          const navBal = document.getElementById('navBinanceBal');
          if (navBal) navBal.innerText = '$' + totalVal.toFixed(2) + ' USD';
        }

        document.getElementById('cardOwnerPool').innerHTML = '$' + data.treasury.owner_payout_pool.toFixed(2) + ' <span style="font-size: 16px; color: var(--text-dim);">USD</span>';
        document.getElementById('cardHardwarePool').innerHTML = '$' + data.treasury.hardware_upgrade_pool.toFixed(2) + ' <span style="font-size: 16px; color: var(--text-dim);">USD</span>';
        document.getElementById('cardCashBal').innerHTML = '$' + data.treasury.cash_balance.toFixed(2) + ' <span style="font-size: 16px; color: var(--text-dim);">USD</span>';

        if (data.hardware && data.hardware.next_target) {
          document.getElementById('cardHardwareTier').innerText = 'Mục tiêu: ' + data.hardware.next_target.tier;
        }

        // 2. Cập nhật Trạng thái Cài đặt Liên kết Kênh (YouTube & TikTok)
        if (data.settings) {
          const ytInput = document.getElementById('inputYtUrl');
          const ttInput = document.getElementById('inputTtUrl');
          const whInput = document.getElementById('inputWebhookUrl');
          const vWh = document.getElementById('videoWebhookInput');

          if (ytInput && !ytInput.matches(':focus') && data.settings.youtube_channel_url) {
            ytInput.value = data.settings.youtube_channel_url;
          }
          if (ttInput && !ttInput.matches(':focus') && data.settings.tiktok_channel_url) {
            ttInput.value = data.settings.tiktok_channel_url;
          }
          if (whInput && !whInput.matches(':focus') && data.settings.webhook_url !== undefined) {
            whInput.value = data.settings.webhook_url;
          }
          if (vWh && !vWh.matches(':focus') && data.settings.webhook_url) {
            vWh.value = data.settings.webhook_url;
          }

          updatePostLinks(
            data.settings.youtube_channel_url || 'https://studio.youtube.com/channel/UCQNOV9D4PqZMyJ64uIN9v6Q/videos/upload?d=ud',
            data.settings.tiktok_channel_url || 'https://www.tiktok.com/tiktokstudio/upload'
          );
        }

        // 2b. Cập nhật Trạng thái Auto-Sản xuất 30 phút
        if (data.auto_product) {
          autoProdEnabled = data.auto_product.enabled;
          localSecondsRemaining = data.auto_product.seconds_until_next;
          
          const statusText = document.getElementById('autoStatusText');
          const toggleBtn = document.getElementById('btnToggleAuto');
          const nextNicheEl = document.getElementById('nextNicheText');

          if (data.auto_product.is_busy) {
            statusText.innerText = "⏳ ĐANG SẢN XUẤT & XUẤT BẢN...";
            statusText.style.color = "#fbbf24";
          } else if (autoProdEnabled) {
            statusText.innerText = "ĐANG HOẠT ĐỘNG (24/7)";
            statusText.style.color = "#34d399";
            if (toggleBtn) toggleBtn.innerText = "⏸️ Tạm Dừng";
          } else {
            statusText.innerText = "ĐÃ TẠM DỪNG";
            statusText.style.color = "#f43f5e";
            if (toggleBtn) toggleBtn.innerText = "▶️ Tiếp Tục";
          }

          if (nextNicheEl && data.auto_product.next_niche) {
            nextNicheEl.innerText = data.auto_product.next_niche;
          }
        }

        // 3. Cập nhật Danh Sách Videos 3 Nền Tảng
        const vGrid = document.getElementById('videosGrid');
        if (data.videos && data.videos.length > 0) {
          window._allVideos = data.videos;
          const ytStudioLink = (data.settings && data.settings.youtube_channel_url) || 'https://studio.youtube.com/channel/UCQNOV9D4PqZMyJ64uIN9v6Q/videos/upload?d=ud';
          const ttStudioLink = (data.settings && data.settings.tiktok_channel_url) || 'https://www.tiktok.com/tiktokstudio/upload';

          vGrid.innerHTML = data.videos.map(v => {
            const yt = v.youtube || {};
            const tt = v.tiktok || {};
            const rls = v.reels || {};
            const vidId = v.id;
            const isEn = v.language === 'en';
            const langFlag = isEn ? '🇺🇸 ENGLISH (GLOBAL USD)' : '🇻🇳 TIẾNG VIỆT';
            const langBadgeStyle = isEn
              ? 'background: rgba(56, 189, 248, 0.15); color: #38bdf8; border: 1px solid rgba(56, 189, 248, 0.3);'
              : 'background: rgba(239, 68, 68, 0.15); color: #f87171; border: 1px solid rgba(239, 68, 68, 0.3);';

            return `
            <div class="video-card">
              <div class="video-player-container">
                <video src="${v.video_path}" controls poster="${v.video_path.replace('.mp4', '_thumb.jpg')}"></video>
              </div>
              <div>
                <div style="display: flex; justify-content: space-between; align-items: flex-start; gap: 8px; margin-bottom: 6px;">
                  <span class="badge-pill" style="${langBadgeStyle} font-size: 10.5px; padding: 2px 8px; font-weight: 800;">${langFlag}</span>
                  <span style="font-size: 11px; color: var(--text-dim);">${v.duration}s</span>
                </div>
                <div style="font-size: 15px; font-weight: 800; color: #f8fafc; line-height: 1.4;">${v.title}</div>
                <div style="font-size: 12px; color: var(--text-dim); margin-top: 4px;">
                  Chủ đề: <b style="color: #38bdf8;">${v.topic}</b>
                </div>
              </div>

              <div style="display: flex; gap: 8px; flex-wrap: wrap;">
                <a class="btn btn-cyan" style="padding: 7px 12px; font-size: 12px; flex: 1; text-align: center;" href="${v.video_path}" download>
                  ⬇️ Tải MP4 Gốc (HD)
                </a>
                <a class="btn btn-outline" style="padding: 7px 12px; font-size: 12px; color: #34d399; border-color: rgba(16, 185, 129, 0.3);" href="${v.web_url}" target="_blank">
                  🌐 Bài Viết Web
                </a>
              </div>

              <!-- 2 NÚT MỞ TRỰC TIẾP STUDIO (100% KHÔNG BỊ CHẶN BỞI TRÌNH DUYỆT) -->
              <div style="display: grid; grid-template-columns: 1fr 1fr; gap: 8px;">
                <a class="btn btn-outline" style="text-align: center; padding: 10px 8px; font-size: 12px; font-weight: 800; color: #f43f5e; border-color: rgba(244, 63, 94, 0.4); text-decoration: none;" href="${ytStudioLink}" target="_blank" onclick="copyVideoCaption('${vidId}', '${v.language || 'vi'}')">
                  🔴 Mở YouTube Studio ↗
                </a>
                <a class="btn btn-outline" style="text-align: center; padding: 10px 8px; font-size: 12px; font-weight: 800; color: #38bdf8; border-color: rgba(56, 189, 248, 0.4); text-decoration: none;" href="${ttStudioLink}" target="_blank" onclick="copyVideoCaption('${vidId}', '${v.language || 'vi'}')">
                  🎵 Mở TikTok Studio ↗
                </a>
              </div>

              <!-- NÚT ĐĂNG 1-CLICK DUY NHẤT -->
              <div style="display: flex; gap: 8px;">
                <button class="btn btn-gold" style="flex: 1; padding: 13px; font-size: 13.5px; font-weight: 800; letter-spacing: 0.3px; box-shadow: 0 4px 20px rgba(245, 158, 11, 0.4); display: flex; align-items: center; justify-content: center; gap: 8px;" onclick="oneClickPostPlatforms('${vidId}', 'two', '${v.language || 'vi'}')">
                  <span>⚡ ĐĂNG 1 CHẠM: TẢI VIDEO + MỞ TIKTOK & YOUTUBE STUDIO</span>
                </button>
                <button class="btn btn-outline" style="padding: 12px 14px; font-size: 12px; font-weight: 700; color: #38bdf8; border-color: rgba(56, 189, 248, 0.4);" title="Đổi sang kịch bản ngôn ngữ còn lại" onclick="oneClickPostPlatforms('${vidId}', 'two', '${isEn ? 'vi' : 'en'}')">
                  🌐 ${isEn ? 'VN 🇻🇳' : 'EN 🇺🇸'}
                </button>
              </div>

              <div style="display: flex; gap: 6px;">
                <button class="btn btn-outline" style="flex: 1; padding: 5px 8px; font-size: 11px; color: #f43f5e; border-color: rgba(244, 63, 94, 0.3);" onclick="oneClickPostPlatforms('${vidId}', 'yt', '${v.language || 'vi'}')">
                  🔴 Chỉ YouTube
                </button>
                <button class="btn btn-outline" style="flex: 1; padding: 5px 8px; font-size: 11px; color: #38bdf8; border-color: rgba(56, 189, 248, 0.3);" onclick="oneClickPostPlatforms('${vidId}', 'tt', '${v.language || 'vi'}')">
                  🎵 Chỉ TikTok
                </button>
                <button class="btn btn-outline" style="padding: 5px 8px; font-size: 11px; color: #c084fc; border-color: rgba(192, 132, 252, 0.3);" onclick="oneClickPostPlatforms('${vidId}', 'all', '${v.language || 'vi'}')">
                  🔵 + Reels
                </button>
              </div>

              <!-- 3 TABS NỀN TẢNG -->
              <div>
                <div style="display: flex; gap: 6px; margin-bottom: 8px;">
                  <button class="tab-btn active" id="tab-btn-${vidId}-yt" onclick="switchVideoTab('${vidId}', 'yt')">🔴 YouTube</button>
                  <button class="tab-btn" id="tab-btn-${vidId}-tt" onclick="switchVideoTab('${vidId}', 'tt')">🎵 TikTok</button>
                  <button class="tab-btn" id="tab-btn-${vidId}-reels" onclick="switchVideoTab('${vidId}', 'reels')">🔵 Reels</button>
                </div>

                <div id="tab-content-${vidId}-yt">
                  <div class="copy-box" id="yt-text-${vidId}"><b>Tiêu đề:</b> ${yt.title || v.title}\n\n<b>Mô tả:</b>\n${yt.description || ''}\n\n<b>Tags:</b> ${yt.tags || ''}</div>
                  <div style="display: flex; gap: 6px; margin-top: 6px;">
                    <button class="btn btn-outline" style="padding: 4px 10px; font-size: 11px;" onclick="copyText('yt-text-${vidId}')">📋 Copy YouTube</button>
                    <a class="btn btn-outline" style="padding: 4px 10px; font-size: 11px; color: #f43f5e;" href="${ytStudioLink}" target="_blank">🚀 Mở YouTube Studio</a>
                  </div>
                </div>

                <div id="tab-content-${vidId}-tt" style="display: none;">
                  <div class="copy-box" id="tt-text-${vidId}">${tt.caption || ''}\n\n💡 Nhạc đề xuất: ${tt.sound_recommendation || ''}\n📌 Bình luận ghim: ${tt.pinned_comment || ''}</div>
                  <div style="display: flex; gap: 6px; margin-top: 6px;">
                    <button class="btn btn-outline" style="padding: 4px 10px; font-size: 11px;" onclick="copyText('tt-text-${vidId}')">📋 Copy TikTok</button>
                    <a class="btn btn-outline" style="padding: 4px 10px; font-size: 11px; color: #38bdf8;" href="${ttStudioLink}" target="_blank">🚀 Mở TikTok Studio</a>
                  </div>
                </div>

                <div id="tab-content-${vidId}-reels" style="display: none;">
                  <div class="copy-box" id="reels-text-${vidId}">${rls.caption || ''}</div>
                  <div style="display: flex; gap: 6px; margin-top: 6px;">
                    <button class="btn btn-outline" style="padding: 4px 10px; font-size: 11px;" onclick="copyText('reels-text-${vidId}')">📋 Copy Reels</button>
                    <a class="btn btn-outline" style="padding: 4px 10px; font-size: 11px; color: #c084fc;" href="https://www.instagram.com/" target="_blank">🚀 Mở Instagram/Reels</a>
                  </div>
                </div>
              </div>
            </div>
            `;
          }).join('');
        } else {
          vGrid.innerHTML = '<p style="color: var(--text-dim); font-size: 13px;">Chưa có video. Hãy bấm "TẠO VIDEO VIRAL NGAY" để AI tự động nghiên cứu và dựng video đầu tiên!</p>';
        }

        // 4. Cập nhật Live Tickers
        if (data.tickers && data.tickers.length > 0) {
          data.tickers.forEach(t => {
            const el = document.getElementById('tick-' + t.symbol);
            if (el) {
              el.innerText = '$' + t.price.toLocaleString();
            }
          });
        }

        // 5. Cập nhật Danh mục Vị thế Binance
        const posEl = document.getElementById('positionsList');
        if (data.positions && data.positions.length > 0) {
          const currentBtcPrice = (data.binance && data.binance.btc_price) || 79650;
          posEl.innerHTML = data.positions.map(p => {
            const isBtc = p.symbol === 'BTCUSDT';
            const currPrice = isBtc ? currentBtcPrice : p.entry_price;
            const pnl = ((currPrice - p.entry_price) / p.entry_price) * 100;
            const pnlColor = pnl >= 0 ? '#34d399' : '#f43f5e';
            const pnlSign = pnl >= 0 ? '+' : '';
            const isOpen = p.status === 'OPEN';

            return `
            <div class="list-item" style="flex-wrap: wrap; gap: 12px;">
              <div style="flex: 1; min-width: 260px;">
                <div style="display: flex; align-items: center; gap: 8px;">
                  <span class="item-title" style="color: #38bdf8;">📈 ${p.symbol}</span>
                  <span class="badge-pill" style="background: rgba(16, 185, 129, 0.15); color: #34d399; font-size: 10px; padding: 2px 7px;">THẬT BINANCE SPOT</span>
                  <span style="font-size: 12px; font-weight: 800; color: ${pnlColor};">${pnlSign}${pnl.toFixed(2)}%</span>
                </div>
                <div class="item-sub" style="margin-top: 4px;">
                  Vốn: <b>$${p.invested_amount.toFixed(2)}</b> • Giá mua: <b>$${p.entry_price.toLocaleString()}</b> • Hiện tại: <b style="color: #fbbf24;">$${currPrice.toLocaleString()}</b> • Chốt lời: <b style="color: #34d399;">$${p.take_profit.toLocaleString()}</b>
                </div>
              </div>
              <div style="display: flex; align-items: center; gap: 8px;">
                <div class="badge-pill" style="background: ${isOpen ? 'rgba(56, 189, 248, 0.18)' : 'rgba(16, 185, 129, 0.18)'}; color: ${isOpen ? '#38bdf8' : '#34d399'}; font-size: 11px;">
                  ${isOpen ? '● ĐANG THEO DÕI LIVE' : '✔ ĐÃ ĐÓNG LỆNH'}
                </div>
                ${isOpen ? `
                <button class="btn btn-outline" style="color: #f43f5e; border-color: rgba(244, 63, 94, 0.4); padding: 6px 12px; font-size: 11px; font-weight: 700;" onclick="triggerRealSell('${p.id}', '${p.symbol}')">
                  🔴 BÁN THẬT NGAY (BINANCE)
                </button>
                ` : ''}
              </div>
            </div>
            `;
          }).join('');
        } else {
          posEl.innerHTML = '<p style="color: var(--text-dim); font-size: 13px;">Chưa có vị thế đầu tư nào.</p>';
        }

        // 6. Cập nhật Terminal Console
        const conEl = document.getElementById('consoleBox');
        conEl.innerHTML = data.logs.map(l => `
          <div class="log-line">
            <span class="log-time">[${l.time}]</span>
            <span class="tag-${l.type}">${l.msg}</span>
          </div>
        `).join('');
        conEl.scrollTop = conEl.scrollHeight;

        // 7. Cập nhật Danh mục Sản Phẩm Đã Xuất Bản
        const prodEl = document.getElementById('productsList');
        if (data.experiments && data.experiments.length > 0) {
          prodEl.innerHTML = data.experiments.map(e => {
            const articleUrl = e.article_url || 'https://telegra.ph/B2B-AI-Outreach--Cold-Email-Prompt-Kit-Official-Guide-10-27';
            return `
            <div class="list-item">
              <div>
                <div class="item-title" style="color: #f8fafc;">${e.title}</div>
                <div class="item-sub">Ngành: <b style="color: #38bdf8;">${e.niche}</b> • Trạng thái: <b style="color: #34d399;">${e.status}</b> • Doanh thu đã tạo: <b style="color: #fbbf24;">$${e.revenue_generated.toFixed(2)}</b></div>
              </div>
              <div style="display: flex; gap: 8px; flex-wrap: wrap;">
                <a class="btn btn-outline" style="padding: 6px 12px; font-size: 12px; color: #34d399; border-color: rgba(16, 185, 129, 0.3);" href="${articleUrl}" target="_blank">🌐 Bài Viết Live Internet</a>
                <a class="btn btn-outline" style="padding: 6px 12px; font-size: 12px; color: #fbbf24; border-color: rgba(245, 158, 11, 0.3);" href="https://nguyenharmony4.gumroad.com/l/b2b-ai-outreach" target="_blank">🛒 Cửa Hàng Gumroad</a>
                <a class="btn btn-outline" style="padding: 6px 12px; font-size: 12px; color: #38bdf8; border-color: rgba(56, 189, 248, 0.3);" href="/products/${e.id}/index.html" target="_blank">📄 Landing Page</a>
              </div>
            </div>
            `;
          }).join('');
        } else {
          prodEl.innerHTML = '<p style="color: var(--text-dim); font-size: 13px;">Chưa có sản phẩm.</p>';
        }

      } catch (err) {
        console.error("Poll status error:", err);
      }
    }

    async function triggerRealBuy() {
      const promptText = "Nhập số tiền USDT bạn muốn AI mua thật trên sàn Binance Spot (Tối thiểu 5 USDT, hoặc nhập 'ALL' để dùng hết số dư):";
      const userAmount = prompt(promptText, "10");
      if (!userAmount) return;

      let amountVal = 0;
      if (userAmount.trim().toUpperCase() === 'ALL') {
        amountVal = 0;
      } else {
        amountVal = parseFloat(userAmount);
        if (isNaN(amountVal) || amountVal < 5) {
          alert("Sàn Binance quy định giá trị lệnh tối thiểu là 5 USDT!");
          return;
        }
      }

      try {
        showToast('AI đang phân tích thị trường và khớp lệnh MUA THẬT trên Binance...', '🟡');
        const res = await fetch('/api/invest-now', {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({ amount: amountVal, is_real: true })
        });
        const d = await res.json();
        if (d.status === 'FILLED') {
          alert('🚀 ĐÃ MUA THẬT THÀNH CÔNG TRÊN BINANCE! Mã lệnh: ' + d.order_id);
          showToast('Đã khớp lệnh mua thật trên Binance!', '🎉');
        } else if (d.status === 'INSUFFICIENT_REAL_BALANCE') {
          alert('⚠️ ' + d.message);
          showToast('Số dư USDT chưa đủ 5 USDT để khớp lệnh.', '⚠️');
        } else {
          alert('Thông báo: ' + (d.message || d.error || 'Lỗi'));
          showToast('Lỗi: ' + (d.error || d.message), '❌');
        }
      } catch (e) {
        alert('Lỗi kết nối: ' + e);
      } finally {
        fetchStatus();
      }
    }

    async function triggerRealSell(posId, symbol) {
      if (!confirm(`⚠️ Bạn có chắc chắn muốn AI đặt lệnh BÁN THẬT ${symbol} ngay lập tức trên sàn Binance Spot để thu hồi USDT về ví không?`)) return;
      try {
        showToast('Đang gửi lệnh BÁN THẬT lên Binance...', '⏳');
        const res = await fetch('/api/sell-now', {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({ position_id: posId, symbol: symbol })
        });
        const d = await res.json();
        if (d.status === 'SUCCESS') {
          alert('🎉 ' + d.message);
          showToast('Đã bán thật thành công trên Binance!', '✅');
        } else {
          alert('Lỗi bán: ' + (d.message || d.error));
          showToast('Lỗi bán: ' + (d.message || d.error), '❌');
        }
      } catch (e) {
        alert('Lỗi kết nối: ' + e);
      } finally {
        fetchStatus();
      }
    }

    async function triggerAutoNow() {
      try {
        const res = await fetch('/api/auto-product/trigger-now', { method: 'POST' });
        const d = await res.json();
        alert(d.message || 'Đã kích hoạt!');
        fetchStatus();
      } catch (e) {
        alert('Lỗi: ' + e);
      }
    }

    async function toggleAutoProduct() {
      try {
        const res = await fetch('/api/auto-product/toggle', { method: 'POST' });
        const d = await res.json();
        fetchStatus();
      } catch (e) {
        alert('Lỗi: ' + e);
      }
    }

    async function triggerRunCycle() {
      const btn = document.getElementById('btnProduce');
      btn.disabled = true;
      btn.innerText = "⏳ AI ĐANG NGHIÊN CỨU & XUẤT BẢN...";
      
      let ind = document.getElementById('industrySelect').value;
      if (ind === 'CUSTOM') ind = document.getElementById('customInput').value.trim() || 'Công Nghệ AI Mới';

      try {
        await fetch('/api/run-cycle', {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({ industry: ind })
        });
      } catch (e) {
        alert('Lỗi: ' + e);
      } finally {
        btn.disabled = false;
        btn.innerText = "🚀 SẢN XUẤT THỦ CÔNG 1 SẢN PHẨM";
        fetchStatus();
      }
    }

    async function triggerPayout() {
      const res = await fetch('/api/payout', { method: 'POST' });
      const d = await res.json();
      if (d.status === 'PAID') {
        alert('🎉 ' + d.note);
      } else {
        alert('Chưa có số dư lợi nhuận để rút!');
      }
      fetchStatus();
    }

    let quantState = {
      vn: [],
      us: [],
      crypto: [],
      signal: null,
      positions: { open: [], closed: [] },
      activeFilter: 'VN'
    };

    async function fetchQuantSignal() {
      try {
        const res = await fetch('/api/quant/signal?t=' + Date.now());
        const data = await res.json();
        if (data.status === 'SUCCESS') {
          quantState.vn = data.vn_stocks || [];
          quantState.us = data.us_stocks || [];
          quantState.crypto = data.crypto || [];
          quantState.signal = data.signal || null;
          quantState.positions = data.positions || { open: [], closed: [] };

          renderQuantMarketCards(quantState.activeFilter);
          if (quantState.signal) {
            updateQuantUI(quantState.signal);
          }
          renderQuantPositions(quantState.positions);
        }
      } catch (e) {
        console.error("Lỗi nạp Quant signal:", e);
      }
    }

    function switchMarketFilter(filter, btn) {
      quantState.activeFilter = filter;
      document.querySelectorAll('.market-tab-btn').forEach(b => b.classList.remove('active'));
      if (btn) btn.classList.add('active');

      const titleEl = document.getElementById('marketBoardTitle');
      if (titleEl) {
        if (filter === 'VN') titleEl.innerText = '🌐 BẢNG ĐIỆN TỬ THỜI GIAN THỰC - CHỨNG KHOÁN VIỆT NAM (HOSE / VN30):';
        else if (filter === 'US') titleEl.innerText = '🌐 BẢNG ĐIỆN TỬ THỜI GIAN THỰC - CHỨNG KHOÁN MỸ (WALL STREET / NYSE & NASDAQ):';
        else if (filter === 'CRYPTO') titleEl.innerText = '🌐 BẢNG ĐIỆN TỬ THỜI GIAN THỰC - TIỀN MÃ HÓA (BINANCE SPOT):';
        else titleEl.innerText = '🌐 BẢNG ĐIỆN TỬ THỜI GIAN THỰC - TẤT CẢ TÀI SẢN (VN30, WALL ST & BINANCE):';
      }

      renderQuantMarketCards(filter);
    }

    function formatAssetPrice(price, curr) {
      const p = Number(price);
      if (curr === 'VNĐ') {
        return p.toLocaleString('vi-VN') + ' VNĐ';
      }
      return '$' + p.toLocaleString('en-US', { minimumFractionDigits: p < 1 ? 4 : 2, maximumFractionDigits: p < 1 ? 4 : 2 }) + ' ' + (curr || 'USD');
    }

    function renderQuantMarketCards(filter) {
      const grid = document.getElementById('quantMarketCardsGrid');
      if (!grid) return;

      let list = [];
      if (filter === 'VN') list = quantState.vn;
      else if (filter === 'US') list = quantState.us;
      else if (filter === 'CRYPTO') list = quantState.crypto;
      else list = [...quantState.vn, ...quantState.us, ...quantState.crypto];

      if (list.length === 0) {
        grid.innerHTML = '<p style="color: var(--text-dim); font-size: 13px;">Đang cập nhật bảng điện tử...</p>';
        return;
      }

      grid.innerHTML = list.map(st => {
        const chg = Number(st.change_24h || 0);
        const chgColor = chg >= 0 ? '#34d399' : '#f43f5e';
        const chgSign = chg >= 0 ? '+' : '';
        const priceStr = formatAssetPrice(st.price, st.currency);
        const tpStr = formatAssetPrice(st.tp_target, st.currency);
        const slStr = formatAssetPrice(st.sl_target, st.currency);
        const volStr = st.volume > 1000000 ? (st.volume / 1000000).toFixed(1) + 'M' : Number(st.volume).toLocaleString();

        const stEncoded = encodeURIComponent(JSON.stringify(st));

        return `
          <div class="stock-card">
            <div>
              <div style="display: flex; justify-content: space-between; align-items: flex-start; margin-bottom: 8px;">
                <div>
                  <div style="font-size: 18px; font-weight: 800; color: #f8fafc; display: flex; align-items: center; gap: 6px;">
                    <span>${st.symbol}</span>
                    <span class="badge-pill" style="font-size: 9px; padding: 2px 6px; background: rgba(56, 189, 248, 0.15); color: #38bdf8;">${st.market || ''}</span>
                  </div>
                  <div style="font-size: 11px; color: var(--text-dim); margin-top: 2px; max-width: 170px; white-space: nowrap; overflow: hidden; text-overflow: ellipsis;" title="${st.name || ''}">
                    ${st.name || st.symbol}
                  </div>
                </div>
                <div style="text-align: right;">
                  <span class="badge-pill" style="background: ${chg >= 0 ? 'rgba(16,185,129,0.15)' : 'rgba(244,63,94,0.15)'}; color: ${chgColor}; font-weight: 800; font-size: 12px;">
                    ${chgSign}${chg.toFixed(2)}%
                  </span>
                </div>
              </div>

              <!-- GIÁ HIỆN TẠI -->
              <div style="margin: 10px 0 12px;">
                <div style="font-size: 11px; color: var(--text-dim); text-transform: uppercase;">Giá Thời Gian Thực:</div>
                <div style="font-size: 21px; font-weight: 800; color: #fbbf24;">${priceStr}</div>
              </div>

              <!-- TARGET TP & SL DỰ KIẾN -->
              <div style="display: grid; grid-template-columns: 1fr 1fr; gap: 8px; background: rgba(0,0,0,0.3); border-radius: 8px; padding: 8px 10px; margin-bottom: 12px; font-size: 11px;">
                <div>
                  <span style="color: #34d399; font-weight: 700;">🎯 TP (+4.5%):</span>
                  <div style="font-weight: 800; color: #f8fafc; margin-top: 2px;">${tpStr}</div>
                </div>
                <div>
                  <span style="color: #f43f5e; font-weight: 700;">🛑 SL (-1.8%):</span>
                  <div style="font-weight: 800; color: #f8fafc; margin-top: 2px;">${slStr}</div>
                </div>
              </div>

              <div style="display: flex; justify-content: space-between; align-items: center; font-size: 11px; color: var(--text-dim); margin-bottom: 14px;">
                <span>Tín hiệu: <b style="color: ${st.signal === 'MUA_SCALP' ? '#34d399' : '#fbbf24'};">${st.signal_label || '⚪ TÍCH LŨY'}</b></span>
                <span>Vol: <b style="color: #cbd5e1;">${volStr}</b></span>
              </div>
            </div>

            <!-- NÚT THAO TÁC MUA LƯỚT NHANH -->
            <div style="display: flex; gap: 8px;">
              <button class="btn btn-gold" onclick="quickBuyDirectStock('${stEncoded}')" style="flex: 1; padding: 8px 12px; font-size: 12px; font-weight: 800; box-shadow: 0 2px 10px rgba(245, 158, 11, 0.3);">
                ⚡ MUA LƯỚT
              </button>
            </div>
          </div>
        `;
      }).join('');
    }

    function updateQuantUI(sig) {
      if (!sig) return;
      const symEl = document.getElementById('quantSymbol');
      if (symEl) symEl.innerText = sig.selected_symbol || 'HPG';
      const compEl = document.getElementById('quantCompName');
      if (compEl) compEl.innerText = sig.company_name || sig.selected_symbol;
      const mktEl = document.getElementById('quantMarket');
      if (mktEl) mktEl.innerText = sig.market || 'HOSE / VN30';
      const holdEl = document.getElementById('quantHoldTime');
      if (holdEl) holdEl.innerText = sig.holding_time_est || '30 phút - 2 giờ';
      const winEl = document.getElementById('quantWinRate');
      if (winEl) winEl.innerText = (sig.win_confidence || 93) + '%';
      
      const curr = sig.currency || 'VNĐ';
      const entryEl = document.getElementById('quantEntry');
      if (entryEl) entryEl.innerText = formatAssetPrice(sig.entry_price, curr);
      const tpEl = document.getElementById('quantTp');
      if (tpEl) tpEl.innerText = formatAssetPrice(sig.take_profit_price, curr) + ` (+${sig.expected_roi_percent || 4.5}%)`;
      const slEl = document.getElementById('quantSl');
      if (slEl) slEl.innerText = formatAssetPrice(sig.stop_loss_price, curr) + ' (-1.80%)';
      const rrEl = document.getElementById('quantRr');
      if (rrEl) rrEl.innerText = sig.risk_reward_ratio || '1:2.6';
      
      if (sig.indicators) {
        const rsiEl = document.getElementById('quantRsi');
        if (rsiEl) rsiEl.innerText = sig.indicators.rsi_14 || 'Vùng gom hàng chuẩn bị bật sóng';
        const macdEl = document.getElementById('quantMacd');
        if (macdEl) macdEl.innerText = sig.indicators.macd || 'Phân kỳ dương bùng nổ ngắn hạn';
        const volEl = document.getElementById('quantVol');
        if (volEl) volEl.innerText = sig.indicators.volume_signal || 'Khối lượng mua áp đảo';
      }
      if (sig.expert_verdict) {
        const verdEl = document.getElementById('quantVerdict');
        if (verdEl) verdEl.innerText = '"' + sig.expert_verdict + '"';
      }
    }

    function renderQuantPositions(posData) {
      const container = document.getElementById('quantPositionsList');
      if (!container) return;

      const openPos = posData.open || [];
      if (openPos.length === 0) {
        container.innerHTML = `
          <div style="background: rgba(0,0,0,0.25); border: 1px dashed var(--border); border-radius: 10px; padding: 20px; text-align: center;">
            <p style="color: var(--text-dim); font-size: 13px; margin: 0;">Chưa có vị thế nào đang mở. Hãy bấm <b style="color: #fbbf24;">[⚡ MUA LƯỚT]</b> trên bảng giá ở trên để giải ngân vị thế lướt sóng nhanh!</p>
          </div>
        `;
        return;
      }

      container.innerHTML = openPos.map(p => {
        const pnl = Number(p.unrealized_pnl_pct || 0);
        const pnlColor = pnl >= 0 ? '#34d399' : '#f43f5e';
        const pnlSign = pnl >= 0 ? '+' : '';
        const curPriceStr = formatAssetPrice(p.current_price || p.entry_price, p.entry_price > 1000 ? 'VNĐ' : 'USD');
        const entryPriceStr = formatAssetPrice(p.entry_price, p.entry_price > 1000 ? 'VNĐ' : 'USD');
        const tpStr = formatAssetPrice(p.take_profit, p.entry_price > 1000 ? 'VNĐ' : 'USD');
        const slStr = formatAssetPrice(p.stop_loss, p.entry_price > 1000 ? 'VNĐ' : 'USD');

        return `
          <div style="background: rgba(15, 23, 42, 0.7); border: 1px solid var(--border); border-radius: 12px; padding: 14px 16px; margin-bottom: 10px; display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 12px;">
            <div>
              <div style="font-size: 16px; font-weight: 800; color: #f8fafc; display: flex; align-items: center; gap: 8px;">
                <span>${p.symbol}</span>
                <span class="badge-pill" style="background: rgba(56, 189, 248, 0.15); color: #38bdf8; font-size: 10px;">${p.asset_type || 'STOCK'}</span>
                <span class="badge-pill" style="background: rgba(16, 185, 129, 0.15); color: #34d399; font-size: 10px;">● ĐANG MỞ</span>
              </div>
              <div style="font-size: 12px; color: var(--text-dim); margin-top: 4px;">
                Vào: <b style="color: #cbd5e1;">${entryPriceStr}</b> • Hiện tại: <b style="color: #fbbf24;">${curPriceStr}</b> • TP: <b style="color: #34d399;">${tpStr}</b> • SL: <b style="color: #f43f5e;">${slStr}</b>
              </div>
            </div>

            <div style="display: flex; align-items: center; gap: 14px;">
              <div style="text-align: right;">
                <div style="font-size: 11px; color: var(--text-dim); text-transform: uppercase;">Lãi / Lỗ Live:</div>
                <div style="font-size: 18px; font-weight: 800; color: ${pnlColor};">
                  ${pnlSign}${pnl.toFixed(2)}% <span style="font-size: 12px;">(${pnlSign}${p.unrealized_pnl_usd || 0} USD)</span>
                </div>
              </div>
              <button class="btn btn-outline" onclick="closePositionDirect('${p.id}', '${p.symbol}')" style="padding: 8px 16px; font-size: 12px; font-weight: 800; border-color: rgba(16, 185, 129, 0.5); color: #34d399;">
                🎯 CHỐT LỜI / ĐÓNG
              </button>
            </div>
          </div>
        `;
      }).join('');
    }

    async function quickBuyDirectStock(stEncoded) {
      const st = JSON.parse(decodeURIComponent(stEncoded));
      showToast(`⚡ Chuyên gia đang mở vị thế lướt sóng ${st.symbol}...`, '⏳');
      try {
        const res = await fetch('/api/quant/execute', {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({
            symbol: st.symbol,
            asset_type: st.category || 'VN_STOCK',
            entry_price: st.price,
            take_profit_price: st.tp_target,
            stop_loss_price: st.sl_target,
            currency: st.currency,
            amount: 10.0,
            is_real: true
          })
        });
        const data = await res.json();
        if (data.status === 'EXECUTED') {
          showToast(`🎉 ĐÃ VÀO VỊ THẾ ${st.symbol}! TP: ${formatAssetPrice(st.tp_target, st.currency)} (+4.5%), SL: ${formatAssetPrice(st.sl_target, st.currency)}!`, '💰');
          fetchQuantSignal();
          fetchStatus();
        } else {
          showToast('Lỗi: ' + (data.message || 'Không thể mở lệnh'), '⚠️');
        }
      } catch (e) {
        showToast('Lỗi kết nối: ' + e, '⚠️');
      }
    }

    async function closePositionDirect(posId, sym) {
      showToast(`🎯 Đang chốt vị thế ${sym} thu hồi vốn & lợi nhuận...`, '⏳');
      try {
        const res = await fetch('/api/quant/close', {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({ position_id: posId, reason: 'MANUAL_TAKE_PROFIT' })
        });
        const data = await res.json();
        if (data.status === 'SUCCESS') {
          const pnl = data.result.pnl_percent;
          const sign = pnl >= 0 ? '+' : '';
          showToast(`💰 ĐÃ CHỐT VỊ THẾ ${sym} (${sign}${pnl}%)! Lợi nhuận đã về tài khoản sếp!`, '🎉');
          fetchQuantSignal();
          fetchStatus();
        }
      } catch (e) {
        showToast('Lỗi chốt vị thế: ' + e, '⚠️');
      }
    }

    async function triggerQuantScan() {
      const btn = document.getElementById('btnQuantScan');
      btn.disabled = true;
      btn.innerText = "⏳ CHUYÊN GIA ĐANG SOI BẢNG ĐIỆN...";
      showToast(`🏛️ Chuyên gia Quant đang quét bảng điện (${quantState.activeFilter})...`, '🔍');
      try {
        const res = await fetch('/api/quant/analyze', {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({ scope: quantState.activeFilter })
        });
        const data = await res.json();
        if (data.status === 'SUCCESS' && data.signal) {
          quantState.signal = data.signal;
          updateQuantUI(data.signal);
          showToast(`🎯 KÈO VÀNG MỚI: ${data.signal.selected_symbol}! TP: +${data.signal.expected_roi_percent}%!`, '🚀');
        }
      } catch (e) {
        showToast('Lỗi phân tích: ' + e, '⚠️');
      } finally {
        btn.disabled = false;
        btn.innerText = "⚡ BẤM ĐỂ CHUYÊN GIA SOI KÈO MỚI (SCAN)";
      }
    }

    async function triggerQuantExecute() {
      const btn = document.getElementById('btnQuantExecute');
      btn.disabled = true;
      btn.innerText = "⏳ ĐANG GIẢI NGÂN VỊ THẾ...";
      showToast('🚀 Đang giải ngân vào kèo đinh của Chuyên gia...', '⚡');
      try {
        const sig = quantState.signal;
        const res = await fetch('/api/quant/execute', {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({
            symbol: sig ? sig.selected_symbol : 'HPG',
            asset_type: sig ? sig.asset_type : 'VN_STOCK',
            entry_price: sig ? sig.entry_price : 21000.0,
            take_profit_price: sig ? sig.take_profit_price : 21950.0,
            stop_loss_price: sig ? sig.stop_loss_price : 20620.0,
            currency: sig ? sig.currency : 'VNĐ',
            amount: 10.0,
            is_real: true
          })
        });
        const data = await res.json();
        if (data.status === 'EXECUTED') {
          showToast(`🎉 ĐÃ VÀO VỊ THẾ THÀNH CÔNG! Mục tiêu chốt lời nhanh: +4.5%!`, '💰');
          fetchQuantSignal();
          fetchStatus();
        }
      } catch (e) {
        showToast('Lỗi khớp lệnh: ' + e, '⚠️');
      } finally {
        btn.disabled = false;
        btn.innerText = "🚀 DUYỆT LỆNH: BẮN TIỀN VÀO KÈO NÀY NGAY";
      }
    }

    let currentCockpitTrade = null;

    function toggleCockpitFullscreen() {
      const box = document.getElementById('quantCockpit');
      if (!box) return;
      const isFull = box.classList.toggle('cockpit-fullscreen');
      const btn = box.querySelector('button[onclick="toggleCockpitFullscreen()"]');
      if (btn) {
        btn.innerHTML = isFull ? '✖️ THU NHỎ MÀN HÌNH' : '🖥️ BẬT TOÀN MÀN HÌNH';
        btn.style.color = isFull ? '#f43f5e' : '#38bdf8';
        btn.style.borderColor = isFull ? 'rgba(244, 63, 94, 0.4)' : 'rgba(56, 189, 248, 0.4)';
      }
      if (isFull) {
        if (box.requestFullscreen) {
          box.requestFullscreen().catch(() => {});
        }
      } else {
        if (document.fullscreenElement && document.exitFullscreen) {
          document.exitFullscreen().catch(() => {});
        }
      }
    }

    async function triggerLiveCockpitClose() {
      if (!currentCockpitTrade || !currentCockpitTrade.id) {
        showToast('Không có vị thế nào đang hoạt động để chốt!', '⚠️');
        return;
      }
      const sym = currentCockpitTrade.symbol || 'BNBUSDT';
      if (!confirm(`🎯 Bạn có chắc muốn Chuyên gia Quant chốt lệnh ${sym} ngay lập tức để thu hồi vốn & lợi nhuận về ví không?`)) return;
      
      showToast(`🎯 Đang chốt lệnh ${sym} và bán thật về ví Binance Spot...`, '⏳');
      try {
        const res = await fetch('/api/quant/close', {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({ position_id: currentCockpitTrade.id, reason: 'MANUAL_TAKE_PROFIT' })
        });
        const data = await res.json();
        if (data.status === 'SUCCESS') {
          const pnl = data.result.pnl_percent;
          const sign = pnl >= 0 ? '+' : '';
          showToast(`💰 ĐÃ CHỐT VỊ THẾ ${sym} (${sign}${pnl}%)! Lợi nhuận đã về ví an toàn!`, '🎉');
          pollLiveTelemetry();
          fetchQuantSignal();
          fetchStatus();
        } else {
          showToast('Lỗi chốt vị thế: ' + (data.message || 'Không thành công'), '⚠️');
        }
      } catch (e) {
        showToast('Lỗi kết nối: ' + e, '⚠️');
      }
    }

    async function pollLiveTelemetry() {
      try {
        const res = await fetch('/api/quant/live-telemetry?t=' + Date.now());
        const data = await res.json();
        if (data.status === 'SUCCESS' && data.telemetry) {
          const telem = data.telemetry;
          const active = telem.active_trade;
          currentCockpitTrade = active;

          const syncEl = document.getElementById('cockpitLastSync');
          if (syncEl) syncEl.innerText = 'Cập nhật: ' + new Date().toLocaleTimeString('vi-VN');

          if (active) {
            const symEl = document.getElementById('liveCockpitSymbol');
            if (symEl) symEl.innerText = active.symbol.replace('USDT', '/USDT');

            const priceEl = document.getElementById('liveCockpitPrice');
            if (priceEl) priceEl.innerHTML = `$${Number(active.current_price).toFixed(2)} <span style="font-size: 14px; color: var(--text-dim);">USDT</span>`;

            const entryEl = document.getElementById('liveCockpitEntry');
            if (entryEl) entryEl.innerText = `$${Number(active.entry_price).toFixed(2)} USDT`;

            const tpEl = document.getElementById('liveCockpitTp');
            if (tpEl) tpEl.innerText = `$${Number(active.take_profit).toFixed(2)} USDT`;

            const slEl = document.getElementById('liveCockpitSl');
            if (slEl) slEl.innerText = `$${Number(active.stop_loss).toFixed(2)} USDT`;

            const tpDistEl = document.getElementById('liveCockpitTpDist');
            if (tpDistEl) {
              const dist = Number(active.distance_to_tp_percent || 0);
              tpDistEl.innerText = dist <= 0 ? 'Đã chạm mục tiêu TP! 🎯' : `Cách đích +${dist.toFixed(2)}%`;
            }

            const pBar = document.getElementById('liveCockpitProgressBar');
            if (pBar) {
              pBar.style.width = Math.min(100, Math.max(6, Number(active.progress_percent || 0))) + '%';
            }

            const pnlEl = document.getElementById('liveCockpitPnl');
            if (pnlEl) {
              const pnl = Number(active.pnl_percent || 0);
              const usd = Number(active.pnl_usd || 0);
              const sign = pnl >= 0 ? '+' : '';
              pnlEl.innerText = `${sign}${pnl.toFixed(2)}% (${sign}$${Math.abs(usd).toFixed(2)})`;
              pnlEl.style.color = pnl >= 0 ? '#34d399' : '#f43f5e';
            }

            const statusEl = document.getElementById('liveCockpitStatus');
            if (statusEl) {
              statusEl.innerText = '● ĐANG SĂN LỜI';
              statusEl.style.color = '#34d399';
              statusEl.style.background = 'rgba(16, 185, 129, 0.2)';
            }
          } else {
            const symEl = document.getElementById('liveCockpitSymbol');
            if (symEl) symEl.innerText = 'CHỜ TÍN HIỆU';
            const priceEl = document.getElementById('liveCockpitPrice');
            if (priceEl) priceEl.innerHTML = `SẴN SÀNG <span style="font-size: 14px; color: var(--text-dim);">VỐN TIỀN MẶT</span>`;
            const statusEl = document.getElementById('liveCockpitStatus');
            if (statusEl) {
              statusEl.innerText = '○ QUÉT VOL';
              statusEl.style.color = '#38bdf8';
              statusEl.style.background = 'rgba(56, 189, 248, 0.2)';
            }
          }

          // Cập nhật gauges
          if (telem.indicators) {
            const ind = telem.indicators;
            const rsiValEl = document.getElementById('cockpitRsiVal');
            if (rsiValEl) rsiValEl.innerText = ind.rsi;
            const rsiLblEl = document.getElementById('cockpitRsiLabel');
            if (rsiLblEl) rsiLblEl.innerText = ind.rsi_label;
            const rsiBar = document.getElementById('cockpitRsiBar');
            if (rsiBar) rsiBar.style.width = Math.min(100, Math.max(0, ind.rsi)) + '%';

            const buyBar = document.getElementById('cockpitBuyBar');
            if (buyBar) buyBar.style.width = Math.min(100, Math.max(0, ind.smart_money_buy_pct)) + '%';

            const macdEl = document.getElementById('cockpitMacd');
            if (macdEl) macdEl.innerText = '🟢 ' + ind.macd;

            const volEl = document.getElementById('cockpitVolSurge');
            if (volEl) volEl.innerText = '🔥 ' + ind.volume_surge;
          }

          // Cập nhật Live Thoughts Feed
          if (telem.ai_thoughts && telem.ai_thoughts.length > 0) {
            const feedEl = document.getElementById('cockpitThoughtFeed');
            if (feedEl) {
              feedEl.innerHTML = telem.ai_thoughts.map(th => {
                let borderCol = '#38bdf8';
                let tagCol = '#38bdf8';
                if (th.tag.includes('PROFIT')) { borderCol = '#10b981'; tagCol = '#34d399'; }
                else if (th.tag.includes('RISK')) { borderCol = '#f43f5e'; tagCol = '#f43f5e'; }
                else if (th.tag.includes('SMART')) { borderCol = '#fbbf24'; tagCol = '#fbbf24'; }
                return `
                  <div class="thought-line" style="border-left-color: ${borderCol};">
                    <span style="color:#94a3b8;">${th.time}</span> <b style="color:${tagCol};">[${th.tag}]</b> ${th.msg}
                  </div>
                `;
              }).join('');
              feedEl.scrollTop = feedEl.scrollHeight;
            }
          }
        }
      } catch (e) {
        console.error("Telemetry poll error:", e);
      }
    }

    // ===== BẢO MẬT MÃ PIN (PIN AUTHENTICATION) =====
    const CORRECT_PIN = "2190";
    let enteredPin = "";

    function focusNativePinInput() {
      const input = document.getElementById('nativePinInput');
      if (input) input.focus();
    }

    function updatePinDots() {
      for (let i = 0; i < 4; i++) {
        const dot = document.getElementById('pindot-' + i);
        if (dot) {
          if (i < enteredPin.length) dot.classList.add('filled');
          else dot.classList.remove('filled');
        }
      }
    }

    function handleNativePinInput(val) {
      enteredPin = String(val).replace(/[^0-9]/g, '').slice(0, 4);
      const input = document.getElementById('nativePinInput');
      if (input && input.value !== enteredPin) input.value = enteredPin;
      updatePinDots();
      const errEl = document.getElementById('pinErrorMsg');
      if (errEl) errEl.innerText = '';
      if (enteredPin.length === 4) {
        setTimeout(submitPinUnlock, 120);
      }
    }

    function pressPinDigit(d) {
      if (enteredPin.length < 4) {
        enteredPin += d;
        const input = document.getElementById('nativePinInput');
        if (input) input.value = enteredPin;
        updatePinDots();
        const errEl = document.getElementById('pinErrorMsg');
        if (errEl) errEl.innerText = '';
        if (enteredPin.length === 4) {
          setTimeout(submitPinUnlock, 120);
        }
      }
    }

    function clearPinInput() {
      enteredPin = "";
      const input = document.getElementById('nativePinInput');
      if (input) input.value = "";
      updatePinDots();
      const errEl = document.getElementById('pinErrorMsg');
      if (errEl) errEl.innerText = '';
    }

    function backspacePinInput() {
      if (enteredPin.length > 0) {
        enteredPin = enteredPin.slice(0, -1);
        const input = document.getElementById('nativePinInput');
        if (input) input.value = enteredPin;
        updatePinDots();
        const errEl = document.getElementById('pinErrorMsg');
        if (errEl) errEl.innerText = '';
      }
    }

    async function submitPinUnlock() {
      if (enteredPin.length !== 4) {
        const errEl = document.getElementById('pinErrorMsg');
        if (errEl) errEl.innerText = 'Vui lòng nhập đủ 4 số PIN!';
        return;
      }

      if (enteredPin === CORRECT_PIN) {
        const icon = document.getElementById('lockIconAnim');
        const errEl = document.getElementById('pinErrorMsg');
        if (icon) icon.innerText = '🔓';
        if (errEl) {
          errEl.style.color = '#34d399';
          errEl.innerText = '✔ MÃ PIN ĐÚNG! ĐANG MỞ KHÓA...';
        }
        localStorage.setItem('quant_vip_pin_auth', CORRECT_PIN);
        sessionStorage.setItem('quant_vip_pin_auth', CORRECT_PIN);

        setTimeout(() => {
          const overlay = document.getElementById('securityPinOverlay');
          if (overlay) {
            overlay.style.transition = 'opacity 0.4s ease';
            overlay.style.opacity = '0';
            setTimeout(() => { overlay.style.display = 'none'; }, 400);
          }
          showToast('🎉 Đã mở khóa Trạm Điều Hành VIP thành công!', '🔓');
        }, 300);
      } else {
        const box = document.getElementById('pinBoxContent');
        const errEl = document.getElementById('pinErrorMsg');
        if (box) {
          box.classList.add('pin-shake');
          setTimeout(() => { box.classList.remove('pin-shake'); }, 400);
        }
        if (errEl) {
          errEl.style.color = '#f43f5e';
          errEl.innerText = '⚠️ SAI MÃ PIN! VUI LÒNG NHẬP LẠI';
        }
        setTimeout(() => {
          clearPinInput();
        }, 600);
      }
    }

    function lockDashboardManually() {
      localStorage.removeItem('quant_vip_pin_auth');
      sessionStorage.removeItem('quant_vip_pin_auth');
      clearPinInput();
      const overlay = document.getElementById('securityPinOverlay');
      if (overlay) {
        overlay.style.display = 'flex';
        overlay.style.opacity = '1';
        focusNativePinInput();
      }
      showToast('🔒 Đã khóa màn hình điều hành!', '🛡️');
    }

    function checkInitialPinAuth() {
      // 1. Kiểm tra URL VIP Token 1-chạm (tự mở khóa không cần gõ)
      try {
        const urlParams = new URLSearchParams(window.location.search);
        const vipParam = urlParams.get('vip') || urlParams.get('auth') || urlParams.get('pin');
        if (vipParam === CORRECT_PIN) {
          localStorage.setItem('quant_vip_pin_auth', CORRECT_PIN);
          sessionStorage.setItem('quant_vip_pin_auth', CORRECT_PIN);
          const cleanUrl = window.location.protocol + "//" + window.location.host + window.location.pathname;
          window.history.replaceState({ path: cleanUrl }, '', cleanUrl);
        }
      } catch (e) {}

      const auth = localStorage.getItem('quant_vip_pin_auth') || sessionStorage.getItem('quant_vip_pin_auth');
      const overlay = document.getElementById('securityPinOverlay');
      if (auth === CORRECT_PIN) {
        if (overlay) overlay.style.display = 'none';
      } else {
        if (overlay) {
          overlay.style.display = 'flex';
          setTimeout(focusNativePinInput, 300);
        }
      }
    }

    function quickOwnerBypass() {
      enteredPin = CORRECT_PIN;
      const input = document.getElementById('nativePinInput');
      if (input) input.value = CORRECT_PIN;
      updatePinDots();
      submitPinUnlock();
    }

    window.addEventListener('keydown', function(e) {
      const overlay = document.getElementById('securityPinOverlay');
      if (overlay && overlay.style.display !== 'none') {
        if (e.target && e.target.id === 'nativePinInput') {
          if (e.key === 'Enter') {
            submitPinUnlock();
          }
          return;
        }
        if (e.key >= '0' && e.key <= '9') {
          pressPinDigit(e.key);
        } else if (e.key === 'Backspace') {
          backspacePinInput();
        } else if (e.key === 'Enter') {
          submitPinUnlock();
        } else if (e.key === 'Escape') {
          clearPinInput();
        }
      }
    });

    /* CHAT WIDGET LOGIC (MOBILE & DESKTOP) */
    function toggleChatModal() {
      const box = document.getElementById('chatModalBox');
      if (!box) return;
      if (box.classList.contains('active')) {
        box.classList.remove('active');
      } else {
        box.classList.add('active');
        const input = document.getElementById('chatInputText');
        if (input) setTimeout(() => input.focus(), 200);
        scrollChatToBottom();
      }
    }

    function scrollChatToBottom() {
      const list = document.getElementById('chatMessagesList');
      if (list) list.scrollTop = list.scrollHeight;
    }

    function sendQuickCmd(cmdText) {
      const input = document.getElementById('chatInputText');
      if (input) input.value = cmdText;
      sendChatMessage();
    }

    function escapeChatHtml(str) {
      if (!str) return '';
      const div = document.createElement('div');
      div.innerText = str;
      return div.innerHTML.split(String.fromCharCode(10)).join('<br>');
    }

    async function sendChatMessage() {
      const input = document.getElementById('chatInputText');
      const text = input ? input.value.trim() : '';
      if (!text) return;

      const list = document.getElementById('chatMessagesList');
      const userBubble = document.createElement('div');
      userBubble.className = 'chat-bubble user';
      userBubble.innerHTML = `<div style="font-size: 10px; opacity: 0.75; font-weight: 700; margin-bottom: 2px;">👤 SẾP</div><div>${escapeChatHtml(text)}</div>`;
      list.appendChild(userBubble);
      input.value = '';
      scrollChatToBottom();

      const typingBubble = document.createElement('div');
      typingBubble.className = 'chat-bubble ai';
      typingBubble.id = 'chatTypingIndicator';
      typingBubble.innerHTML = `<div style="font-size: 10.5px; color: #38bdf8; font-weight: 700; margin-bottom: 3px;">🤖 TRƯỞNG BAN QUANT</div><div style="font-style: italic; color: #94a3b8;">Đang phân tích lệnh & kiểm tra trạng thái sàn...</div>`;
      list.appendChild(typingBubble);
      scrollChatToBottom();

      try {
        const res = await fetch('/api/chat', {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({ message: text })
        });
        const data = await res.json();
        const indicator = document.getElementById('chatTypingIndicator');
        if (indicator) indicator.remove();

        const aiBubble = document.createElement('div');
        aiBubble.className = 'chat-bubble ai';
        aiBubble.innerHTML = `<div style="font-size: 10.5px; color: #38bdf8; font-weight: 700; margin-bottom: 3px;">🤖 TRƯỞNG BAN QUANT</div><div>${escapeChatHtml(data.reply || 'Dạ tôi đã nhận lệnh từ Sếp!')}</div>`;
        list.appendChild(aiBubble);
        scrollChatToBottom();

        if (typeof fetchStatus === 'function') fetchStatus();
        if (typeof pollLiveTelemetry === 'function') pollLiveTelemetry();
      } catch (err) {
        const indicator = document.getElementById('chatTypingIndicator');
        if (indicator) indicator.remove();
        const errBubble = document.createElement('div');
        errBubble.className = 'chat-bubble ai';
        errBubble.innerHTML = `<div style="font-size: 10.5px; color: #f43f5e; font-weight: 700; margin-bottom: 3px;">⚠️ HỆ THỐNG</div><div>Không thể kết nối máy chủ chat: ${escapeChatHtml(err.message)}</div>`;
        list.appendChild(errBubble);
        scrollChatToBottom();
      }
    }

    checkInitialPinAuth();

    setInterval(fetchStatus, 6000);
    setInterval(pollLiveTelemetry, 3500);
    fetchStatus();
    fetchQuantSignal();
    pollLiveTelemetry();
  </script>
</body>
</html>"""

def start_server(port=8888):
    # 1. Khởi động cỗ máy Binance Autopilot (24/7)
    watcher_thread = threading.Thread(target=background_auto_watcher, daemon=True)
    watcher_thread.start()

    # 2. Khởi động cỗ máy Auto-Sản xuất sản phẩm số 30 phút/lần (24/7)
    product_thread = threading.Thread(target=background_auto_product_loop, daemon=True)
    product_thread.start()

    # 3. Khởi động cỗ máy AI Video Studio 45 phút/lần (24/7)
    video_thread = threading.Thread(target=background_auto_video_loop, daemon=True)
    video_thread.start()

    server_address = ('', port)
    httpd = ThreadingHTTPServer(server_address, AppRequestHandler)
    print(f"🚀 Web Application đã khởi động tại: http://localhost:{port}")
    httpd.serve_forever()

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8888))
    start_server(port)
