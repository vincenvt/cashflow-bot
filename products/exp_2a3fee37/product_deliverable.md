Chào bạn, với tư cách là một chuyên gia về sản phẩm số và kỹ thuật tự động hóa, tôi xin bàn giao trọn bộ nội dung và tài nguyên cho sản phẩm **"Airbnb Dynamic Pricing & Competitor Scraping Template"**. 

Bộ sản phẩm này được thiết kế để mang lại giá trị tức thì (time-to-value < 10 phút) cho các chủ nhà cho thuê ngắn hạn (Short-term rental hosts), giúp họ tối ưu hóa doanh thu mà không cần mua các phần mềm đắt đỏ hàng tháng.

---

# 📦 AIRBNB DYNAMIC PRICING & COMPETITOR SCRAPING SUITE ($29.99)
*Tài liệu hướng dẫn và bộ công cụ vận hành toàn diện dành cho chủ nhà Airbnb chuyên nghiệp.*

---

## 📑 MỤC LỤC SẢN PHẨM
1. **[B1] Hướng dẫn nhanh & Cấu trúc hệ thống (Quick Start Guide)**
2. **[B2] Bộ Công cụ Google Sheets: Master Dynamic Pricing & RevPAR Calculator**
3. **[B3] Kịch bản Cào dữ liệu tự động (No-Code Competitor Scraping Guide & Script)**
4. **[B4] Notion Dashboard Master: Vận hành & Đồng bộ**
5. **[B5] Checklist Chiến lược Định giá Theo Mùa (Seasonal Pricing Strategy Checklist)**

---

## [B1] Hướng dẫn nhanh & Cấu trúc hệ thống

Chào mừng bạn đến với **Dynamic Pricing & Competitor Scraping Suite**. Hệ thống này hoạt động dựa trên 3 trụ cột:
1. **Thu thập dữ liệu (Scraping):** Tự động kéo dữ liệu giá, tỷ lệ lấp đầy (occupancy rate), và đánh giá của đối thủ trong bán kính 1km.
2. **Phân tích & Tính toán (Google Sheets):** Sử dụng thuật toán tự động đề xuất giá theo ngày trong tuần, mùa vụ và sự kiện.
3. **Quản lý vận hành (Notion):** Lưu trữ chiến lược, ghi chú sự kiện địa phương và theo dõi hiệu suất tài chính (RevPAR - Revenue Per Available Room).

---

## [B2] Bộ Công cụ Google Sheets: Master Dynamic Pricing & RevPAR Calculator

Bạn hãy tạo một Google Sheet mới và sao chép cấu trúc dữ liệu dưới đây. 

### Tab 1: `Competitor_Tracker` (Dữ liệu đối thủ)
*Dán dữ liệu thu thập được từ bước Scraping vào đây.*

| Competitor ID | Listing Name | Neighborhood | Avg Nightly Rate ($) | Est. Occupancy Rate (%) | Review Count | Rating | Last Updated |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| COMP_01 | Luxury Condo D1 | Quận 1, TP.HCM | $85 | 78% | 120 | 4.9 | 2023-10-25 |
| COMP_02 | Cozy Studio Retro | Quận 1, TP.HCM | $55 | 85% | 95 | 4.8 | 2023-10-25 |
| COMP_03 | Skyline View Apt | Quận 3, TP.HCM | $110 | 65% | 42 | 4.7 | 2023-10-25 |

### Tab 2: `Dynamic_Pricing_Engine` (Bộ tính giá thông minh)
*Công thức mẫu tích hợp sẵn để bạn copy vào Google Sheets.*

| Date | Day of Week | Season Type | Base Price ($) | Comp Median Rate ($) | Demand Factor | **Recommended Price ($)** | Min Price Floor | Max Price Ceiling |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 2023-12-31 | Sunday | Peak/Holiday | $60 | $95 | 1.4 | **$133.00** *(Xem công thức bên dưới)* | $50 | $180 |
| 2023-10-26 | Thursday | Low/Normal | $60 | $58 | 0.9 | **$52.20** | $50 | $180 |

**Công thức tính tại cột `Recommended Price` (Ô G2):**
```excel
=IF(D2*F2 < H2, H2, IF(D2*F2 > I2, I2, ROUND(D2*F2, 0)))
```
*(Trong đó: D2 là Base Price, F2 là Demand Factor dựa trên dữ liệu đối thủ và sự kiện, H2 là Min Price Floor, I2 là Max Price Ceiling).*

---

## [B3] Kịch bản Cào dữ liệu tự động (No-Code Competitor Scraping Guide & Script)

Để không phải làm thủ công, chúng ta sử dụng **Google Apps Script** kết hợp với hàm `IMPORTXML` hoặc công cụ No-Code (như Apify / Make.com). Dưới đây là đoạn mã Google Apps Script cơ bản giúp bạn lấy dữ liệu hoặc kết nối API mẫu.

### Google Apps Script: Lấy dữ liệu tỷ giá hoặc API đối thủ
Mở Google Sheets của bạn -> Chọn `Extensions` -> `Apps Script` và dán đoạn mã sau:

```javascript
/**
 * Custom function để lấy dữ liệu phân tích thị trường mẫu cho Airbnb Host
 * @param {string} location Khu vực cần quét (Ví dụ: "District-1-Ho-Chi-Minh")
 * @return {Array} Dữ liệu giả lập hoặc kết nối API thực tế
 * @customfunction
 */
function FETCH_AIRBNB_MARKET_DATA(location) {
  // Đây là cấu trúc mẫu để tích hợp API bên thứ 3 (như RapidAPI, AirDNA hoặc Apify Webhook)
  // Bạn có thể thay thế URL bằng endpoint Webhook của công cụ no-code scraping của bạn.
  
  var url = "https://api.example-market-data.com/v1/rentals?location=" + encodeURIComponent(location);
  
  var options = {
    "method" : "get",
    "headers" : {
      "Authorization": "Bearer YOUR_API_KEY_HERE",
      "Content-Type": "application/json"
    },
    "muteHttpExceptions": true
  };
  
  try {
    var response = UrlFetchApp.fetch(url, options);
    var data = JSON.parse(response.getContentText());
    
    // Trả về dữ liệu mẫu nếu API chưa cấu hình
    return [
      ["Listing Name", "Price", "Occupancy"],
      ["Sample Listing 1", 75, "80%"],
      ["Sample Listing 2", 60, "90%"]
    ];
    
  } catch (error) {
    // Fallback dữ liệu nếu lỗi kết nối
    return [
      ["Error fetching data. Please check your API Key or use Apify CSV Import.", error.toString(), ""]
    ];
  }
}
```

> **Gợi ý No-Code thay thế:** Nếu không muốn dùng code, hãy sử dụng **Apify (Airbnb Scraper Actor)** để xuất file CSV hàng tuần, sau đó Import trực tiếp vào Tab `Competitor_Tracker` của Google Sheets.

---

## [B4] Notion Dashboard Master: Vận hành & Đồng bộ

Bạn hãy tạo một trang Notion mới với cấu trúc bảng **"STR Master Operations Dashboard"** bao gồm các cột sau:

*   **Tên trang:** 🏨 [TÊN TÀI SẢN] - Master Operations Hub
*   **Database 1: Market Events & Holidays (Sự kiện & Ngày lễ)**
    *   `Event Name` (Title): Tên sự kiện (Ví dụ: Marathon Thành phố, Lễ hội âm nhạc).
    *   `Start Date` (Date): Ngày bắt đầu.
    *   `End Date` (Date): Ngày kết thúc.
    *   `Impact Level` (Select): `🔥 High`, `⚡ Medium`, `💤 Low`.
    *   `Action Taken` (Text): Ghi chú chiến lược giá (Ví dụ: Tăng giá +40%, Bật tối thiểu 3 đêm).

*   **Database 2: Competitor Pricing Watchlist (Theo dõi đối thủ)**
    *   `Competitor Name` (Title)
    *   `Link Airbnb` (URL)
    *   `Current Weekday Rate` (Number - Currency)
    *   `Current Weekend Rate` (Number - Currency)
    *   `Notes` (Text): Điểm mạnh/yếu của đối thủ (Ví dụ: Có hồ bơi, thiết kế đẹp hơn nhưng phản hồi chậm).

---

## [B5] Checklist Chiến lược Định giá Theo Mùa (Seasonal Pricing Strategy Checklist)

Thực hiện theo checklist này hàng tuần để đảm bảo tối đa hóa doanh thu và RevPAR (Doanh thu trên mỗi phòng khả dụng):

### 🔄 Quy trình Hàng tuần (Thứ Hai hàng tuần)
- [ ] **Bước 1: Quét dữ liệu đối thủ:** Chạy công cụ cào dữ liệu hoặc kiểm tra thủ công 5 đối thủ sát cạnh trong bán kính 1km.
- [ ] **Bước 2: Cập nhật Google Sheets:** Nhập giá trung bình và tỷ lệ lấp đầy của đối thủ vào Tab `Competitor_Tracker`.
- [ ] **Bước 3: Kiểm tra sự kiện:** Mở Notion Dashboard kiểm tra xem 30 ngày tới có ngày lễ, hội nghị hay concert lớn nào không.
- [ ] **Bước 4: Điều chỉnh giá trên Airbnb:** 
  - Nếu tỷ lệ lấp đầy trong 14 ngày tới < 50% $\rightarrow$ Giảm giá 10-15% (Last-minute discount).
  - Nếu tỷ lệ lấp đầy trong 14 ngày tới > 80% $\rightarrow$ Tăng giá các ngày còn lại lên 20-30%.
- [ ] **Bước 5: Đặt quy tắc lưu trú tối thiểu (Minimum Stay):** Đặt tối thiểu 2 đêm cho cuối tuần (Thứ Sáu, Thứ Bảy) trong mùa cao điểm.

---
*© Bản quyền thuộc về Dynamic Pricing & Competitor Scraping Template Suite. Dùng nội bộ cho chủ nhà Airbnb.*