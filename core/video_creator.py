"""
Autonomous Short-form Video Generator Engine
Renders native 9:16 vertical MP4 videos with dynamic captions,
voiceover narration, and viral formatting for TikTok, YouTube Shorts, and Reels.
"""
import os
import sys
import re
import subprocess
try:
    import numpy as np
    import imageio
    import imageio_ffmpeg
    from PIL import Image, ImageDraw, ImageFont
except ImportError:
    np = None
    imageio = None
    imageio_ffmpeg = None
    Image = None
    ImageDraw = None
    ImageFont = None
from typing import Dict, Any, List, Optional
from datetime import datetime

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

VIDEOS_DIR = os.path.join(PROJECT_ROOT, "products", "videos")
os.makedirs(VIDEOS_DIR, exist_ok=True)

class VideoCreator:
    def __init__(self):
        self.ffmpeg_exe = imageio_ffmpeg.get_ffmpeg_exe() if imageio_ffmpeg else "ffmpeg"
        self.font_path = "/System/Library/Fonts/Supplemental/Arial Bold.ttf"
        if not os.path.exists(self.font_path):
            self.font_path = "/System/Library/Fonts/Helvetica.ttc"

    def _get_font(self, size: int):
        try:
            return ImageFont.truetype(self.font_path, size)
        except:
            return ImageFont.load_default()

    def generate_voiceover(self, script_text: str, output_path: str, language: str = "vi") -> float:
        """
        Sinh giọng đọc AI tự nhiên bằng macOS TTS:
        - Tiếng Việt: Voice Linh (vi_VN)
        - Tiếng Anh: Voice Samantha (en_US)
        và chuyển đổi sang file âm thanh AAC.
        """
        temp_aiff = output_path.replace(".m4a", ".aiff")
        try:
            voice = "Samantha" if language == "en" else "Linh"
            res = subprocess.run(["say", "-v", voice, "-o", temp_aiff, script_text], check=False)
            if res.returncode != 0 or not os.path.exists(temp_aiff):
                # Fallback nếu máy chưa tải voice chỉ định
                subprocess.run(["say", "-o", temp_aiff, script_text], check=True)

            # Chuyển đổi sang .m4a qua ffmpeg
            subprocess.run([
                self.ffmpeg_exe, "-y", "-i", temp_aiff,
                "-c:a", "aac", "-b:a", "128k", output_path
            ], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=True)

            # Đo độ dài chính xác của audio
            probe = subprocess.run([self.ffmpeg_exe, "-i", temp_aiff], stderr=subprocess.PIPE, text=True)
            m = re.search(r"Duration: (\d{2}):(\d{2}):(\d{2}\.\d{2})", probe.stderr)
            duration = 15.0
            if m:
                h, mn, s = m.groups()
                duration = int(h) * 3600 + int(mn) * 60 + float(s)

            if os.path.exists(temp_aiff):
                os.remove(temp_aiff)

            return max(5.0, round(duration, 2))
        except Exception as e:
            print("Lỗi tạo voiceover:", e)
            return 15.0

    def wrap_text(self, text: str, font, max_width: int, draw: ImageDraw.Draw) -> List[str]:
        """Chia văn bản thành các dòng vừa vặn với chiều ngang màn hình."""
        words = text.split()
        lines = []
        current_line = []
        for word in words:
            current_line.append(word)
            test_line = " ".join(current_line)
            bbox = draw.textbbox((0, 0), test_line, font=font)
            width = bbox[2] - bbox[0]
            if width > max_width:
                current_line.pop()
                lines.append(" ".join(current_line))
                current_line = [word]
        if current_line:
            lines.append(" ".join(current_line))
        return lines

    def render_frame(
        self,
        width: int,
        height: int,
        scene: Dict[str, Any],
        topic: str,
        progress: float,
        scene_time_progress: float,
        language: str = "vi"
    ) -> np.ndarray:
        """Vẽ từng khung hình video dọc 9:16 phong cách hiện đại sắc nét."""
        img = Image.new("RGB", (width, height), color=(10, 15, 29))
        draw = ImageDraw.Draw(img)

        # 1. Gradient nền mờ ảo sang trọng
        for y in range(height):
            # Gradient từ xanh đêm #0b1329 xuống đen #04060a
            ratio = y / height
            r = int(11 * (1 - ratio) + 4 * ratio)
            g = int(19 * (1 - ratio) + 6 * ratio)
            b = int(41 * (1 - ratio) + 10 * ratio)
            draw.line([(0, y), (width, y)], fill=(r, g, b))

        # Hiệu ứng quả cầu ánh sáng Cyan ở giữa màn hình
        aura_center = (width // 2, height // 2 - 50)
        aura_radius = 280
        draw.ellipse([
            (aura_center[0] - aura_radius, aura_center[1] - aura_radius),
            (aura_center[0] + aura_radius, aura_center[1] + aura_radius)
        ], fill=(16, 28, 56))

        # 2. Header Pill trên cùng
        brand_font = self._get_font(24)
        badge_text = "AI WEALTH BOT • VIRAL SHORTS" if language == "en" else "BOT KIẾM TIỀN • AI VIRAL SHORTS"
        draw.rounded_rectangle([(width // 2 - 240, 70), (width // 2 + 240, 120)], radius=25, fill=(15, 23, 42), outline=(56, 189, 248), width=2)
        draw.text((width // 2 - 210, 82), badge_text, fill=(56, 189, 248), font=brand_font)

        # 3. Topic Tag
        topic_font = self._get_font(22)
        tag_text = f"🔥 {topic.upper()}"
        draw.text((width // 2 - 160, 150), tag_text, fill=(251, 191, 36), font=topic_font)

        # 4. Main Highlight Caption Box (Chữ to in hoa ở trung tâm)
        default_cap = "THE 1% WEALTH SECRET" if language == "en" else "BÍ MẬT KIẾM TIỀN 2026"
        caption = scene.get("caption", default_cap)
        cap_font = self._get_font(42)
        cap_lines = self.wrap_text(caption, cap_font, width - 120, draw)
        
        cap_start_y = height // 2 - 160
        box_padding = 18
        line_height = 55
        total_box_h = len(cap_lines) * line_height + box_padding * 2

        draw.rounded_rectangle([
            (50, cap_start_y - box_padding),
            (width - 50, cap_start_y + total_box_h - box_padding)
        ], radius=18, fill=(0, 0, 0), outline=(251, 191, 36), width=3)

        for i, line in enumerate(cap_lines):
            bbox = draw.textbbox((0, 0), line, font=cap_font)
            line_w = bbox[2] - bbox[0]
            draw.text(((width - line_w) // 2, cap_start_y + i * line_height), line, fill=(251, 191, 36), font=cap_font)

        # 5. Voiceover Subtitle Text (Lời thuyết minh chạy bên dưới)
        sub_text = scene.get("voice_text", "")
        sub_font = self._get_font(30)
        sub_lines = self.wrap_text(sub_text, sub_font, width - 140, draw)

        sub_start_y = cap_start_y + total_box_h + 50
        for i, line in enumerate(sub_lines):
            bbox = draw.textbbox((0, 0), line, font=sub_font)
            line_w = bbox[2] - bbox[0]
            # Shadow
            draw.text(((width - line_w) // 2 + 2, sub_start_y + i * 42 + 2), line, fill=(0, 0, 0), font=sub_font)
            draw.text(((width - line_w) // 2, sub_start_y + i * 42), line, fill=(248, 250, 252), font=sub_font)

        # 6. Call To Action Banner ở đáy
        cta_font = self._get_font(26)
        cta_text = "👉 CLICK LINK IN BIO / DESCRIPTION" if language == "en" else "👉 BẤM LINK DƯỚI BIO / MÔ TẢ ĐỂ NHẬN TRỌN BỘ"
        draw.rounded_rectangle([(40, height - 170), (width - 40, height - 100)], radius=16, fill=(225, 29, 72))
        bbox = draw.textbbox((0, 0), cta_text, font=cta_font)
        cta_w = bbox[2] - bbox[0]
        draw.text(((width - cta_w) // 2, height - 148), cta_text, fill=(255, 255, 255), font=cta_font)

        # 7. Progress Bar ở mép dưới cùng
        bar_y = height - 16
        draw.rectangle([(0, bar_y), (width, height)], fill=(30, 41, 59))
        progress_w = int(width * progress)
        if progress_w > 0:
            draw.rectangle([(0, bar_y), (progress_w, height)], fill=(56, 189, 248))

        return np.array(img)

    def create_video_from_package(self, video_pkg: Dict[str, Any]) -> Dict[str, Any]:
        """
        Dựng trọn vẹn 1 video dọc chuẩn MP4 hoàn chỉnh kèm audio thuyết minh:
        1. Tạo audio giọng đọc AI
        2. Dựng từng khung hình video theo kịch bản các phân cảnh
        3. Ghép audio và video bằng ffmpeg
        4. Tạo thumbnail ảnh đại diện và trang xem video trực tuyến
        """
        vid_id = video_pkg.get("id", f"vid_{datetime.now().strftime('%H%M%S')}")
        title = video_pkg.get("title", "AI Video")
        topic = video_pkg.get("topic", "Tài Chính & Kiếm Tiền")
        scenes = video_pkg.get("scenes", [])

        if not scenes:
            return {"status": "ERROR", "message": "Không có phân cảnh để tạo video."}

        # Ghép toàn bộ lời thuyết minh
        full_script = " ".join(s.get("voice_text", "") for s in scenes)
        audio_file = os.path.join(VIDEOS_DIR, f"{vid_id}_audio.m4a")
        temp_video_file = os.path.join(VIDEOS_DIR, f"{vid_id}_temp.mp4")
        final_video_file = os.path.join(VIDEOS_DIR, f"{vid_id}.mp4")
        thumb_file = os.path.join(VIDEOS_DIR, f"{vid_id}_thumb.jpg")
        preview_html_file = os.path.join(VIDEOS_DIR, f"{vid_id}.html")

        language = video_pkg.get("language", "vi")

        # 1. Sinh Voiceover (theo ngôn ngữ)
        duration = self.generate_voiceover(full_script, audio_file, language=language)

        # 2. Sinh Video Frames
        fps = 24
        total_frames = int(duration * fps)
        width, height = 720, 1280
        frames_per_scene = max(1, total_frames // len(scenes))

        # Tạo sẵn base background image một lần duy nhất để tối ưu tốc độ x10
        base_bg = Image.new("RGB", (width, height), color=(10, 15, 29))
        draw_base = ImageDraw.Draw(base_bg)
        for y in range(height):
            ratio = y / height
            r = int(11 * (1 - ratio) + 4 * ratio)
            g = int(19 * (1 - ratio) + 6 * ratio)
            b = int(41 * (1 - ratio) + 10 * ratio)
            draw_base.line([(0, y), (width, y)], fill=(r, g, b))

        aura_center = (width // 2, height // 2 - 50)
        aura_radius = 280
        draw_base.ellipse([
            (aura_center[0] - aura_radius, aura_center[1] - aura_radius),
            (aura_center[0] + aura_radius, aura_center[1] + aura_radius)
        ], fill=(16, 28, 56))

        writer = imageio.get_writer(temp_video_file, fps=fps, codec="libx264")

        first_frame = None
        for frame_idx in range(total_frames):
            scene_idx = min(frame_idx // frames_per_scene, len(scenes) - 1)
            current_scene = scenes[scene_idx]
            global_progress = frame_idx / total_frames
            scene_progress = (frame_idx % frames_per_scene) / max(1, frames_per_scene)

            # Copy base background
            img = base_bg.copy()
            draw = ImageDraw.Draw(img)

            # 2. Header Pill trên cùng
            brand_font = self._get_font(24)
            badge_text = "AI WEALTH BOT • VIRAL SHORTS" if language == "en" else "BOT KIẾM TIỀN • AI VIRAL SHORTS"
            draw.rounded_rectangle([(width // 2 - 240, 70), (width // 2 + 240, 120)], radius=25, fill=(15, 23, 42), outline=(56, 189, 248), width=2)
            draw.text((width // 2 - 210, 82), badge_text, fill=(56, 189, 248), font=brand_font)

            # 3. Topic Tag
            topic_font = self._get_font(22)
            tag_text = f"🔥 {topic.upper()}"
            draw.text((width // 2 - 160, 150), tag_text, fill=(251, 191, 36), font=topic_font)

            # 4. Main Highlight Caption Box (Chữ to in hoa ở trung tâm)
            caption = current_scene.get("caption", "BÍ MẬT KIẾM TIỀN 2026")
            cap_font = self._get_font(42)
            cap_lines = self.wrap_text(caption, cap_font, width - 120, draw)
            
            cap_start_y = height // 2 - 160
            box_padding = 18
            line_height = 55
            total_box_h = len(cap_lines) * line_height + box_padding * 2

            draw.rounded_rectangle([
                (50, cap_start_y - box_padding),
                (width - 50, cap_start_y + total_box_h - box_padding)
            ], radius=18, fill=(0, 0, 0), outline=(251, 191, 36), width=3)

            for i, line in enumerate(cap_lines):
                bbox = draw.textbbox((0, 0), line, font=cap_font)
                line_w = bbox[2] - bbox[0]
                draw.text(((width - line_w) // 2, cap_start_y + i * line_height), line, fill=(251, 191, 36), font=cap_font)

            # 5. Voiceover Subtitle Text (Lời thuyết minh chạy bên dưới)
            sub_text = current_scene.get("voice_text", "")
            sub_font = self._get_font(30)
            sub_lines = self.wrap_text(sub_text, sub_font, width - 140, draw)

            sub_start_y = cap_start_y + total_box_h + 50
            for i, line in enumerate(sub_lines):
                bbox = draw.textbbox((0, 0), line, font=sub_font)
                line_w = bbox[2] - bbox[0]
                draw.text(((width - line_w) // 2 + 2, sub_start_y + i * 42 + 2), line, fill=(0, 0, 0), font=sub_font)
                draw.text(((width - line_w) // 2, sub_start_y + i * 42), line, fill=(248, 250, 252), font=sub_font)

            # 6. Call To Action Banner ở đáy
            cta_font = self._get_font(26)
            cta_text = "👉 CLICK LINK IN BIO / DESCRIPTION TO GET ACCESS" if language == "en" else "👉 BẤM LINK DƯỚI BIO / MÔ TẢ ĐỂ NHẬN TRỌN BỘ"
            draw.rounded_rectangle([(40, height - 170), (width - 40, height - 100)], radius=16, fill=(225, 29, 72))
            bbox = draw.textbbox((0, 0), cta_text, font=cta_font)
            cta_w = bbox[2] - bbox[0]
            draw.text(((width - cta_w) // 2, height - 148), cta_text, fill=(255, 255, 255), font=cta_font)

            # 7. Progress Bar ở mép dưới cùng
            bar_y = height - 16
            draw.rectangle([(0, bar_y), (width, height)], fill=(30, 41, 59))
            progress_w = int(width * global_progress)
            if progress_w > 0:
                draw.rectangle([(0, bar_y), progress_w, height], fill=(56, 189, 248))

            frame = np.array(img)
            if frame_idx == 0:
                first_frame = frame
            writer.append_data(frame)

        writer.close()

        # Lưu Thumbnail
        if first_frame is not None:
            Image.fromarray(first_frame).save(thumb_file, quality=90)

        # 3. Ghép Audio và Video vào final_video_file
        if os.path.exists(audio_file):
            subprocess.run([
                self.ffmpeg_exe, "-y",
                "-i", temp_video_file,
                "-i", audio_file,
                "-c:v", "copy",
                "-c:a", "aac",
                "-shortest",
                final_video_file
            ], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=True)
            if os.path.exists(temp_video_file):
                os.remove(temp_video_file)
            if os.path.exists(audio_file):
                os.remove(audio_file)
        else:
            os.rename(temp_video_file, final_video_file)

        # 4. Tạo trang xem preview video trực tuyến
        web_player_html = f"""<!DOCTYPE html>
<html><head><meta charset="UTF-8"><title>{title}</title><style>
body {{ background: #06090f; color: #fff; font-family: sans-serif; display: flex; flex-direction: column; align-items: center; padding: 20px; }}
.player {{ width: 360px; height: 640px; border-radius: 16px; overflow: hidden; box-shadow: 0 10px 40px rgba(0,0,0,0.8); border: 1px solid rgba(255,255,255,0.1); }}
video {{ width: 100%; height: 100%; object-fit: cover; }}
.meta {{ max-width: 500px; margin-top: 20px; text-align: center; }}
a.btn {{ display: inline-block; background: #38bdf8; color: #000; padding: 12px 24px; border-radius: 8px; font-weight: bold; text-decoration: none; margin-top: 15px; }}
</style></head><body>
<div class="player"><video src="/products/videos/{vid_id}.mp4" controls autoplay loop playsinline></video></div>
<div class="meta">
<h2>{title}</h2>
<p style="color: #94a3b8; font-size: 14px;">Thời lượng: {duration}s • Chủ đề: {topic}</p>
<a class="btn" href="/products/videos/{vid_id}.mp4" download>⬇️ TẢI FILE VIDEO MP4 VỀ MÁY</a>
</div>
</body></html>"""
        with open(preview_html_file, "w", encoding="utf-8") as f:
            f.write(web_player_html)

        return {
            "status": "SUCCESS",
            "video_id": vid_id,
            "title": title,
            "topic": topic,
            "duration": duration,
            "video_path": final_video_file,
            "thumbnail_path": thumb_file,
            "preview_url": f"/products/videos/{vid_id}.html",
            "download_url": f"/products/videos/{vid_id}.mp4"
        }

if __name__ == "__main__":
    from core.video_scout import VideoContentScout
    scout = VideoContentScout()
    pkg = scout.scout_viral_video_package("Tài Chính Thông Minh")
    print("Generating video for:", pkg["title"])
    creator = VideoCreator()
    res = creator.create_video_from_package(pkg)
    print("Video Render Result:", res)
