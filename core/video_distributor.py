"""
Autonomous Video Distribution Hub for 3 Platforms:
- YouTube Shorts
- TikTok
- Facebook & Instagram Reels
Handles multi-platform packaging, webhooks, and live web showcase publishing.
"""
import os
import sys
import json
import urllib.request
from typing import Dict, Any, List, Optional
from datetime import datetime

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

from core.autonomous_publisher import AutonomousWebPublisher

class VideoDistributor:
    def __init__(self):
        self.web_publisher = AutonomousWebPublisher()

    def package_for_platforms(self, video_data: Dict[str, Any], raw_pkg: Dict[str, Any]) -> Dict[str, Any]:
        """
        Đóng gói video kèm toàn bộ metadata, hashtags, mô tả và liên kết tải
        chuẩn định dạng tối ưu thuật toán của 3 nền tảng mạng xã hội lớn nhất.
        """
        title = video_data.get("title", "AI Video")
        topic = video_data.get("topic", "Tài Chính")
        duration = video_data.get("duration", 20.0)
        vid_id = video_data.get("video_id", "")
        hashtags_list = raw_pkg.get("hashtags", ["#shorts", "#tiktok", "#reels", "#kiemtienonline"])
        hashtags_str = " ".join(hashtags_list)

        yt_meta = raw_pkg.get("youtube", {})
        tt_meta = raw_pkg.get("tiktok", {})
        reels_meta = raw_pkg.get("reels", {})

        # 1. Gói YouTube Shorts
        youtube_package = {
            "platform": "YouTube Shorts",
            "title": yt_meta.get("title", f"{title} #shorts")[:95],
            "description": f"{yt_meta.get('description', title)}\n\n👉 Nhận bộ tài liệu & công cụ tự động hóa tại: https://nguyenharmony4.gumroad.com/l/b2b-ai-outreach\n\n{hashtags_str}",
            "tags": ", ".join(yt_meta.get("tags", ["shorts", "kiem tien online", "ai", "kinh doanh"])),
            "upload_url": "https://studio.youtube.com/channel/UCQNOV9D4PqZMyJ64uIN9v6Q/videos/upload?d=ud"
        }

        # 2. Gói TikTok
        tiktok_package = {
            "platform": "TikTok",
            "caption": f"{tt_meta.get('caption', title)} {hashtags_str}",
            "sound_recommendation": tt_meta.get("sound_recommendation", "Trending Phonk / Upbeat Lo-fi"),
            "pinned_comment": tt_meta.get("comment_pinned", "👇 Link nhận tài liệu và công cụ tự động mình để ở bio trang cá nhân nhé!"),
            "upload_url": "https://www.tiktok.com/tiktokstudio/upload"
        }

        # 3. Gói Facebook & Instagram Reels
        reels_package = {
            "platform": "Facebook & Instagram Reels",
            "caption": f"{reels_meta.get('caption', title)}\n\n💡 Bạn nghĩ sao về điều này? Hãy bình luận bên dưới nhé!\n🔗 Link chi tiết ở bio trang cá nhân.\n\n{hashtags_str}",
            "upload_url": "https://www.instagram.com/"
        }

        # 4. Xuất bản bài viết bài giảng / video transcript lên Telegraph
        scenes = raw_pkg.get("scenes", [])
        transcript_md = f"# {title}\n\n**Chủ đề:** {topic} • **Thời lượng:** {duration} giây\n\n## Kịch Bản Phân Cảnh:\n"
        for s in scenes:
            transcript_md += f"- **{s.get('caption')}**: {s.get('voice_text')}\n"

        transcript_md += f"\n👉 Tải video MP4 gốc: /products/videos/{vid_id}.mp4\n"

        pub_res = self.web_publisher.publish_article(
            title=f"Video Transcript: {title}",
            markdown_content=transcript_md,
            gumroad_url="https://nguyenharmony4.gumroad.com/l/b2b-ai-outreach"
        )
        web_article_url = pub_res.get("live_public_url", "")

        return {
            "status": "SUCCESS",
            "video_id": vid_id,
            "title": title,
            "topic": topic,
            "language": raw_pkg.get("language", "vi"),
            "duration": duration,
            "video_file": f"/products/videos/{vid_id}.mp4",
            "thumbnail_file": f"/products/videos/{vid_id}_thumb.jpg",
            "preview_url": f"/products/videos/{vid_id}.html",
            "web_article_url": web_article_url,
            "youtube": youtube_package,
            "tiktok": tiktok_package,
            "reels": reels_package,
            "published_at": datetime.utcnow().isoformat()
        }

    def dispatch_webhook(self, webhook_url: str, package_data: Dict[str, Any]) -> Dict[str, Any]:
        """Bắn dữ liệu video qua Webhook (Zapier, Make.com, Telegram Bot) để auto-post."""
        try:
            # Chuẩn bị payload chuẩn cho Make.com / Zapier
            vid_id = package_data.get("id") or package_data.get("video_id")
            title = package_data.get("title", "")
            yt = package_data.get("youtube", {})
            tt = package_data.get("tiktok", {})
            
            payload = {
                "event": "VIDEO_PUBLISH_READY",
                "video_id": vid_id,
                "title": title,
                "youtube": {
                    "title": yt.get("title", title),
                    "description": yt.get("description", ""),
                    "tags": yt.get("tags", "")
                },
                "tiktok": {
                    "caption": tt.get("caption", title),
                    "sound": tt.get("sound_recommendation", ""),
                    "comment": tt.get("pinned_comment", "")
                },
                "video_filename": f"{vid_id}.mp4",
                "web_url": package_data.get("web_url", ""),
                "timestamp": datetime.utcnow().isoformat()
            }

            req = urllib.request.Request(
                webhook_url,
                data=json.dumps(payload, ensure_ascii=False).encode("utf-8"),
                headers={"Content-Type": "application/json", "User-Agent": "CashflowAgent/2.0"}
            )
            with urllib.request.urlopen(req, timeout=12) as resp:
                code = resp.getcode()
                return {"status": "SUCCESS", "response_code": code, "message": "Đã gửi dữ liệu sang Make.com thành công!"}
        except Exception as e:
            return {"status": "ERROR", "error": str(e), "message": f"Lỗi gửi Webhook: {e}"}

if __name__ == "__main__":
    dist = VideoDistributor()
    print("VideoDistributor ready.")
