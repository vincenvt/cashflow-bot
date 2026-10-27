"""
Unified AI Video Management Service
Orchestrates Content Scouting, Video Rendering, and 3-Platform Distribution.
"""
import os
import sys
import json
from datetime import datetime
from typing import Dict, Any, List, Optional

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

from db.database import get_connection
from core.video_scout import VideoContentScout
from core.video_creator import VideoCreator
from core.video_distributor import VideoDistributor

class VideoManager:
    def __init__(self):
        self.scout = VideoContentScout()
        self.creator = VideoCreator()
        self.distributor = VideoDistributor()

    def generate_and_publish_viral_video(self, topic: Optional[str] = None, webhook_url: Optional[str] = None, language: str = "vi") -> Dict[str, Any]:
        """
        Quy trình khép kín tự động:
        1. Tìm ý tưởng & viết kịch bản viral (Hook, phân cảnh, CTA, Hashtags) theo ngôn ngữ (vi/en)
        2. Dựng video MP4 dọc 9:16 có giọng đọc AI + phụ đề nổi bật
        3. Đóng gói cho 3 nền tảng (YouTube Shorts, TikTok, Facebook/Instagram Reels)
        4. Xuất bản bài viết live trên Telegraph
        5. Lưu trữ vào cơ sở dữ liệu SQLite
        6. Tự động bắn webhook nếu được cấu hình
        """
        # 1. Tìm Content & Viết kịch bản
        raw_pkg = self.scout.scout_viral_video_package(topic, language=language)
        vid_id = raw_pkg["id"]
        title = raw_pkg["title"]
        chosen_topic = raw_pkg["topic"]

        # 2. Dựng Video MP4
        video_res = self.creator.create_video_from_package(raw_pkg)
        if video_res.get("status") != "SUCCESS":
            return video_res

        # 3. Đóng gói cho 3 nền tảng & Xuất bản Telegraph
        dist_res = self.distributor.package_for_platforms(video_res, raw_pkg)

        # 4. Ghi nhận vào cơ sở dữ liệu
        conn = get_connection()
        cursor = conn.cursor()
        now = datetime.utcnow().isoformat()
        full_script = " ".join(s.get("voice_text", "") for s in raw_pkg.get("scenes", []))

        cursor.execute("""
            INSERT OR REPLACE INTO videos (
                id, title, topic, script_text, video_path, duration,
                hashtags, youtube_copy, tiktok_copy, reels_copy, web_url, language, created_at
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            vid_id,
            title,
            chosen_topic,
            full_script,
            dist_res.get("video_file", ""),
            dist_res.get("duration", 0.0),
            json.dumps(raw_pkg.get("hashtags", []), ensure_ascii=False),
            json.dumps(dist_res.get("youtube", {}), ensure_ascii=False),
            json.dumps(dist_res.get("tiktok", {}), ensure_ascii=False),
            json.dumps(dist_res.get("reels", {}), ensure_ascii=False),
            dist_res.get("web_article_url", ""),
            language,
            now
        ))
        conn.commit()
        conn.close()

        # 5. Bắn Webhook nếu có (hoặc lấy từ system_settings)
        wh = webhook_url
        if not wh:
            try:
                conn_s = get_connection()
                cur_s = conn_s.cursor()
                cur_s.execute("SELECT value FROM system_settings WHERE key = 'webhook_url'")
                row = cur_s.fetchone()
                if row and row["value"]:
                    wh = row["value"].strip()
                conn_s.close()
            except Exception:
                pass

        if wh:
            self.distributor.dispatch_webhook(wh, dist_res)

        return dist_res

    def get_all_videos(self) -> List[Dict[str, Any]]:
        """Lấy danh sách các video đã sản xuất từ database."""
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM videos ORDER BY created_at DESC")
        rows = cursor.fetchall()
        conn.close()

        videos = []
        for r in rows:
            v = dict(r)
            try:
                v["hashtags"] = json.loads(v["hashtags"]) if v.get("hashtags") else []
                v["youtube"] = json.loads(v["youtube_copy"]) if v.get("youtube_copy") else {}
                v["tiktok"] = json.loads(v["tiktok_copy"]) if v.get("tiktok_copy") else {}
                v["reels"] = json.loads(v["reels_copy"]) if v.get("reels_copy") else {}
            except:
                pass
            videos.append(v)
        return videos

if __name__ == "__main__":
    vm = VideoManager()
    print("Testing VideoManager end-to-end...")
    res = vm.generate_and_publish_viral_video("Kiếm Tiền Online Bằng AI")
    print("Video Created & Packaged:", res.get("title"))
    print("Web Article URL:", res.get("web_article_url"))
