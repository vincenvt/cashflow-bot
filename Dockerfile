FROM python:3.11-slim

# Cài đặt ffmpeg và các công cụ cần thiết trên Linux
RUN apt-get update && apt-get install -y --no-install-recommends \
    ffmpeg \
    curl \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app

# Cài đặt dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Sao chép toàn bộ mã nguồn
COPY . .

# Đảm bảo thư mục db và products tồn tại
RUN mkdir -p /app/db /app/products

ENV PORT=8888
EXPOSE 8888

CMD ["python3", "app.py"]
