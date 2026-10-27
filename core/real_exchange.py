"""
Real Exchange Execution Engine (Binance Spot REST API)
Executes real market buy/sell orders using HMAC SHA256 authentication.
Strictly restricted to Spot Trading with ZERO withdrawal access.
"""
import hmac
import hashlib
import time
import urllib.parse
import urllib.request
import json
import os
import math
from typing import Dict, Any, Optional

class RealExchangeEngine:
    def __init__(self, api_key: Optional[str] = None, api_secret: Optional[str] = None):
        self.api_key = api_key or os.getenv("BINANCE_API_KEY")
        self.api_secret = api_secret or os.getenv("BINANCE_API_SECRET")

        if not self.api_key or not self.api_secret:
            # Tự động đọc từ file .env
            env_file = os.path.join(os.path.dirname(os.path.dirname(__file__)), ".env")
            if os.path.exists(env_file):
                with open(env_file, "r", encoding="utf-8") as f:
                    for line in f:
                        line = line.strip()
                        if line and not line.startswith("#") and "=" in line:
                            k, v = line.split("=", 1)
                            if k.strip() == "BINANCE_API_KEY" and not self.api_key:
                                self.api_key = v.strip()
                            elif k.strip() == "BINANCE_API_SECRET" and not self.api_secret:
                                self.api_secret = v.strip()

        self.base_url = "https://api.binance.com"

    def _sign_query(self, params: Dict[str, Any]) -> str:
        """Ký xác thực yêu cầu bằng mã bí mật HMAC SHA256."""
        params["timestamp"] = int(time.time() * 1000)
        query_str = urllib.parse.urlencode(params)
        signature = hmac.new(
            self.api_secret.encode("utf-8"),
            query_str.encode("utf-8"),
            hashlib.sha256
        ).hexdigest()
        return f"{query_str}&signature={signature}"

    def check_connection_and_balance(self) -> Dict[str, Any]:
        """Kiểm tra kết nối tài khoản thật và xem số dư USDT khả dụng."""
        if not self.api_key or not self.api_secret:
            return {"status": "NO_KEYS", "message": "Chưa điền API Key và Secret Key của sàn."}

        signed_params = self._sign_query({})
        url = f"{self.base_url}/api/v3/account?{signed_params}"
        req = urllib.request.Request(url, headers={"X-MBX-APIKEY": self.api_key})

        try:
            with urllib.request.urlopen(req, timeout=10) as resp:
                data = json.loads(resp.read().decode("utf-8"))
                balances = data.get("balances", [])
                usdt_bal = next((float(b["free"]) for b in balances if b["asset"] == "USDT"), 0.0)
                btc_bal = next((float(b["free"]) for b in balances if b["asset"] == "BTC"), 0.0)

                # Lấy giá BTC/USDT hiện tại để tính tổng giá trị tài sản
                btc_price = 0.0
                try:
                    price_req = urllib.request.urlopen(f"{self.base_url}/api/v3/ticker/price?symbol=BTCUSDT", timeout=5)
                    btc_price = float(json.loads(price_req.read().decode("utf-8")).get("price", 0.0))
                except Exception:
                    pass

                btc_val = btc_bal * btc_price
                total_val = usdt_bal + btc_val

                return {
                    "status": "CONNECTED",
                    "can_trade": data.get("canTrade", False),
                    "usdt_balance": round(usdt_bal, 2),
                    "btc_balance": round(btc_bal, 8),
                    "btc_price": round(btc_price, 2),
                    "btc_value_usd": round(btc_val, 2),
                    "total_account_usd": round(total_val, 2),
                    "p2p_initial_vnd": "500,000 VNĐ",
                    "account_type": data.get("accountType")
                }
        except Exception as e:
            return {"status": "ERROR", "message": str(e)}

    def place_spot_market_buy(self, symbol: str, quote_amount_usd: float) -> Dict[str, Any]:
        """Đặt lệnh MUA thật bằng USDT theo giá thị trường."""
        params = {
            "symbol": symbol,
            "side": "BUY",
            "type": "MARKET",
            "quoteOrderQty": f"{quote_amount_usd:.2f}"
        }
        signed_params = self._sign_query(params)
        url = f"{self.base_url}/api/v3/order"
        req = urllib.request.Request(
            url,
            data=signed_params.encode("utf-8"),
            headers={"X-MBX-APIKEY": self.api_key, "Content-Type": "application/x-www-form-urlencoded"},
            method="POST"
        )
        try:
            with urllib.request.urlopen(req, timeout=10) as resp:
                res = json.loads(resp.read().decode("utf-8"))
                return {
                    "status": "FILLED",
                    "order_id": res.get("orderId"),
                    "symbol": symbol,
                    "cummulative_quote_qty": float(res.get("cummulativeQuoteQty", 0.0)),
                    "executed_qty": float(res.get("executedQty", 0.0))
                }
        except Exception as e:
            return {"status": "FAILED", "error": str(e)}

    def _format_quantity(self, symbol: str, qty: float) -> str:
        """Định dạng khối lượng coin chuẩn theo LOT_SIZE của Binance để tránh lỗi từ chối lệnh."""
        precisions = {
            "BTCUSDT": 5,
            "ETHUSDT": 4,
            "SOLUSDT": 3,
            "BNBUSDT": 3,
            "ADAUSDT": 1
        }
        prec = precisions.get(symbol, 4)
        factor = 10 ** prec
        rounded_down = math.floor(qty * factor) / factor
        return f"{rounded_down:.{prec}f}"

    def place_spot_market_sell(self, symbol: str, quantity: float) -> Dict[str, Any]:
        """Đặt lệnh BÁN thật để chốt lời hoặc cắt lỗ thu tiền về."""
        qty_str = self._format_quantity(symbol, quantity)
        params = {
            "symbol": symbol,
            "side": "SELL",
            "type": "MARKET",
            "quantity": qty_str
        }
        signed_params = self._sign_query(params)
        url = f"{self.base_url}/api/v3/order"
        req = urllib.request.Request(
            url,
            data=signed_params.encode("utf-8"),
            headers={"X-MBX-APIKEY": self.api_key, "Content-Type": "application/x-www-form-urlencoded"},
            method="POST"
        )
        try:
            with urllib.request.urlopen(req, timeout=10) as resp:
                res = json.loads(resp.read().decode("utf-8"))
                return {
                    "status": "FILLED",
                    "order_id": res.get("orderId"),
                    "symbol": symbol,
                    "cummulative_quote_qty": float(res.get("cummulativeQuoteQty", 0.0))
                }
        except Exception as e:
            return {"status": "FAILED", "error": str(e)}
