"""
100% Autonomous Internet Publisher
Publishes marketing articles and playbooks directly to public web platforms
without requiring any manual login, captchas, or third-party approvals.
"""
import urllib.request
import urllib.error
import json
import os
from typing import Dict, Any, List, Optional
from datetime import datetime

class AutonomousWebPublisher:
    def __init__(self):
        self.account_token_file = os.path.join(os.path.dirname(os.path.dirname(__file__)), "db", "telegraph_token.json")
        self.access_token = self._get_or_create_account()

    def _get_or_create_account(self) -> str:
        """Tạo hoặc đọc token tài khoản tác giả tự động."""
        if os.path.exists(self.account_token_file):
            try:
                with open(self.account_token_file, "r", encoding="utf-8") as f:
                    data = json.load(f)
                    return data.get("access_token", "")
            except:
                pass

        # Tạo tài khoản tác giả tự động mới 100% qua API
        try:
            req = urllib.request.Request(
                "https://api.telegra.ph/createAccount",
                data=json.dumps({
                    "short_name": "GrowthAI",
                    "author_name": "Autonomous Growth Lab",
                    "author_url": "https://gumroad.com"
                }).encode("utf-8"),
                headers={"Content-Type": "application/json"}
            )
            with urllib.request.urlopen(req, timeout=15) as resp:
                res = json.loads(resp.read().decode("utf-8"))
                token = res.get("result", {}).get("access_token", "")
                os.makedirs(os.path.dirname(self.account_token_file), exist_ok=True)
                with open(self.account_token_file, "w", encoding="utf-8") as f:
                    json.dump({"access_token": token, "created_at": datetime.utcnow().isoformat()}, f)
                return token
        except Exception as e:
            print("Lỗi tạo tài khoản xuất bản tự động:", e)
            return ""

    def publish_article(self, title: str, markdown_content: str, gumroad_url: str) -> Dict[str, Any]:
        """
        Xuất bản bài viết hoàn chỉnh lên Internet công cộng 100% tự động.
        Đính kèm link mua hàng Gumroad để dẫn khách về thanh toán.
        """
        if not self.access_token:
            self.access_token = self._get_or_create_account()

        # Chuyển đổi nội dung thành các node HTML có cấu trúc cho Telegraph
        nodes = []
        
        # Banner mở đầu kêu gọi hành động
        nodes.append({
            "tag": "p",
            "children": [
                {"tag": "b", "children": ["⚡ Official Release: "]},
                {"tag": "a", "attrs": {"href": gumroad_url}, "children": [f"Get the full {title} on Gumroad ($9.00)"]}
            ]
        })
        nodes.append({"tag": "hr"})

        # Phân tích từng dòng markdown để tạo văn bản đẹp
        lines = markdown_content.split("\n")
        for line in lines:
            line = line.strip()
            if not line:
                continue
            if line.startswith("# "):
                nodes.append({"tag": "h3", "children": [line[2:].strip()]})
            elif line.startswith("## "):
                nodes.append({"tag": "h4", "children": [line[3:].strip()]})
            elif line.startswith("### "):
                nodes.append({"tag": "p", "children": [{"tag": "b", "children": [line[4:].strip()]}]})
            elif line.startswith("- ") or line.startswith("* "):
                nodes.append({"tag": "li", "children": [line[2:].strip()]})
            elif line.startswith("👉") or "http" in line:
                nodes.append({
                    "tag": "p",
                    "children": [
                        {"tag": "b", "children": ["👉 "]},
                        {"tag": "a", "attrs": {"href": gumroad_url}, "children": ["Click here to download the complete kit via Gumroad"]}
                    ]
                })
            else:
                nodes.append({"tag": "p", "children": [line]})

        # Banner chốt sale ở cuối bài
        nodes.append({"tag": "hr"})
        nodes.append({
            "tag": "p",
            "children": [
                {"tag": "b", "children": ["🔥 Instant Lifetime Access: "]},
                {"tag": "a", "attrs": {"href": gumroad_url}, "children": [f"Order {title} directly here ($9.00 USD)"]}
            ]
        })

        # Gửi lệnh xuất bản trực tiếp lên Internet
        try:
            req = urllib.request.Request(
                "https://api.telegra.ph/createPage",
                data=json.dumps({
                    "access_token": self.access_token,
                    "title": title[:64],
                    "author_name": "Growth AI Lab",
                    "content": nodes[:100], # Telegraph nhận tối đa 100 node một trang
                    "return_content": False
                }).encode("utf-8"),
                headers={"Content-Type": "application/json"}
            )
            with urllib.request.urlopen(req, timeout=20) as resp:
                result = json.loads(resp.read().decode("utf-8"))
                if result.get("ok"):
                    live_url = result.get("result", {}).get("url", "")
                    return {
                        "status": "SUCCESS",
                        "live_public_url": live_url,
                        "published_at": datetime.utcnow().isoformat()
                    }
                else:
                    return {"status": "FAILED", "error": result.get("error", "Unknown error")}
        except Exception as e:
            return {"status": "ERROR", "error": str(e)}

if __name__ == "__main__":
    pub = AutonomousWebPublisher()
    res = pub.publish_article(
        title="B2B AI Outreach & Cold Email Master Playbook",
        markdown_content="""# Comprehensive Cold Email Playbook
This playbook teaches you how to scale outbound campaigns with AI.
## Key Rules
- Verify your domain with SPF, DKIM, DMARC.
- Keep emails under 75 words.
- Use soft CTAs instead of asking for meetings immediately.""",
        gumroad_url="https://nguyenharmony4.gumroad.com/l/b2b-ai-outreach"
    )
    print("Test Publish Result:", res)
