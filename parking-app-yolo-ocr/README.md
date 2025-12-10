# 🚗 Hệ Thống Quản Lý Xe Chung Cư

Hệ thống nhận diện biển số xe tự động sử dụng YOLOv8 và EasyOCR, tích hợp quản lý cư dân, thẻ tháng và thanh toán.

## 🎯 Tính Năng

### ✅ Đã Hoàn Thành
- **Đăng nhập & phân quyền**  
  - Tài khoản `admin` / `guard` lưu trong PostgreSQL (`app_users`).  
  - Admin mới thấy tab **Cài đặt**, guard chỉ thao tác quét xe, thẻ tháng, lịch sử, thống kê.
- **Nhận diện biển số tự động**  
  - YOLOv8 phát hiện biển số, EasyOCR đọc ký tự.  
  - Tiền xử lý ảnh: CLAHE, Gaussian blur, OTSU, padding, thử hai nền trắng/đen.  
  - Hậu xử lý: chuẩn hóa biển số VN (cả định dạng mới, hỗ trợ ký tự `Đ`), sửa các ký tự dễ nhầm (O/0, I/1, S/5...).
- **Quản lý xe vào/ra**  
  - Tự động tra cứu thông tin căn hộ, cư dân, thẻ tháng.  
  - Ghi nhận phiên gửi xe, lưu ảnh xe vào/ra và ảnh biển số.  
  - Cảnh báo nếu xe đã có trong bãi, hoặc nằm trong danh sách blacklist.
- **Cảnh báo bãi xe đầy**  
  - So sánh số xe đang đỗ với `total_parking_slots` trong **Cài đặt**.  
  - Khi đạt ngưỡng, hệ thống cảnh báo, guard có thể quyết định vẫn cho xe vào hoặc từ chối.
- **Quản lý thẻ tháng**  
  - Thêm/gia hạn/thanh toán thẻ tháng cho cư dân hoặc khách.  
  - Giá thẻ lấy từ bảng `parking_rates`, cấu hình trong tab Cài đặt.  
  - Hệ thống cảnh báo thẻ sắp hết hạn qua view `expiring_cards`.
- **Thanh toán & in hóa đơn**  
  - Dialog thanh toán dùng chung cho **gửi lượt** và **thẻ tháng**.  
  - Cho phép điều chỉnh số tiền, ghi chú lý do.  
  - Gửi lượt: không tự in bill, guard chủ động bấm nếu cần.  
  - Thẻ tháng: tự động in bill sau khi xác nhận thanh toán.
- **Thống kê & báo cáo**  
  - Tab **Thống kê** với lọc khoảng ngày (từ ngày/đến ngày).  
  - Số liệu tổng quan: tổng lượt, xe đang đỗ, doanh thu, số tiền chưa thu.  
  - Hai biểu đồ cột: **Tổng lượt gửi xe theo ngày** và **Doanh thu theo ngày (nghìn VNĐ)**.  
  - Bảng chi tiết theo ngày, có splitter cho phép kéo thay đổi tỷ lệ với biểu đồ.
- **Lịch sử ra/vào**  
  - Xem, lọc lịch sử theo ngày, biển số, loại xe.  
  - Tra cứu nhanh phục vụ đối soát và báo cáo.
- **Quản lý căn hộ & cư dân**  
  - Lưu thông tin căn hộ, chủ hộ, phương tiện gắn với căn hộ.

### 🔄 Hướng Phát Triển Thêm
- Xuất báo cáo Excel/PDF từ tab Lịch sử & Thống kê.
- Tích hợp barrier/gate tự động dựa trên kết quả nhận diện.
- Dashboard web cho ban quản lý (xem từ xa).

## 🛠️ Công Nghệ

- **Backend**: Python 3.9+, PostgreSQL
- **AI/ML**: YOLOv8, EasyOCR
- **Frontend**: PySide6 (Qt)
- **Computer Vision**: OpenCV

## 📋 Yêu Cầu Hệ Thống

- Python 3.9 trở lên
- PostgreSQL 12+
- Webcam (để test nhận diện)
- RAM: 4GB+ (8GB khuyến nghị)
- GPU: Không bắt buộc (có GPU sẽ nhanh hơn)

## 🚀 Cài Đặt

### 1. Clone Repository

```bash
git clone <repository-url>
cd DoAnLienNganh
```

### 2. Cài Đặt Dependencies

```bash
cd parking_app
pip install -r requirements.txt
```

### 3. Setup PostgreSQL

#### Windows:
1. Tải PostgreSQL: https://www.postgresql.org/download/windows/
2. Cài đặt với port `6699` (hoặc port khác)
3. Ghi nhớ password của user `postgres`

#### Kiểm tra:
```bash
psql --version
```

### 4. Cấu Hình Database

```bash
# Copy file cấu hình mẫu
copy .env.example .env

# Sửa file .env với thông tin của bạn
DB_HOST=localhost
DB_PORT=6699
DB_NAME=parking_db
DB_USER=postgres
DB_PASSWORD=YOUR_PASSWORD_HERE
```

### 5. Khởi Tạo Database

```bash
python database/reset_schema.py
```

Kết quả:
- ✅ Các bảng lõi được tạo (apartments, vehicles, parking_sessions, parking_cards, ...)
- ✅ 5 views
- ✅ 4 functions
- ✅ Dữ liệu mẫu (3 căn hộ, 3 xe, 3 thẻ)

Bảng `app_users` (tài khoản đăng nhập) sẽ được tự động tạo khi bạn chạy ứng dụng lần đầu (hàm `ensure_default_admin`).

### 6. Test Kết Nối

```bash
python test_db_conn.py
```

## 🎮 Chạy Ứng Dụng

```bash
python main.py
```

## 📖 Hướng Dẫn Sử Dụng

### Tab 1: Quét Xe Vào/Ra

1. **Bật Camera** - Click "🎥 Bật Camera"
2. **Nhận diện** - Đưa biển số vào camera
3. **Xe Vào** - Click "✅ XE VÀO" hoặc nhấn Enter
4. **Xe Ra** - Khi xe ra, nhận diện lại và click "🚪 XE RA"

#### Luồng Xe Vào:
```
Camera → YOLO phát hiện → OCR đọc biển số
    ↓
Tra cứu database
    ↓
├─ Có thẻ tháng → Miễn phí → Cho vào
├─ Xe cư dân → Ghi nhận → Cho vào
├─ Xe khách → Ghi nhận → Cho vào
└─ Xe blacklist → Cảnh báo → Từ chối
```

#### Luồng Xe Ra:
```
Nhận diện biển số
    ↓
Tìm session vào
    ↓
├─ Có thẻ tháng → Miễn phí → Cho ra
├─ Xe cư dân → Miễn phí → Cho ra
└─ Xe khách → Tính phí → Thanh toán → Cho ra
```

### Tab 2: Quản Lý Thẻ Tháng

- Xem danh sách thẻ còn hiệu lực / đã hết hạn.
- Thêm thẻ tháng mới cho cư dân hoặc khách.
- Gia hạn thẻ; hệ thống tự tính phí theo loại thẻ. 
- Thanh toán tiền thẻ tháng (có in hóa đơn). 
- Cảnh báo thẻ sắp hết hạn dựa trên view `expiring_cards`.

### Tab 3: Lịch Sử Ra/Vào

- Xem lịch sử các phiên gửi xe (vào/ra, thời gian, phí, trạng thái thanh toán).
- Tìm kiếm theo biển số, ngày, loại xe, loại phiên (cư dân/khách).
- Hỗ trợ lọc dữ liệu phục vụ đối soát, báo cáo.

### Tab 4: Thống Kê

- Lọc theo khoảng thời gian (từ ngày/đến ngày).
- Hiển thị số liệu tổng quan: tổng lượt, xe đang đỗ, doanh thu, số tiền chưa thu.
- Biểu đồ cột **Tổng lượt gửi xe theo ngày**.
- Biểu đồ cột **Doanh thu theo ngày (nghìn VNĐ)**.
- Bảng thống kê theo ngày (tổng lượt, lượt cư dân/khách, đang đỗ, đã hoàn thành, doanh thu).

## 🗄️ Cấu Trúc Database

### Bảng Chính:

1. **apartments** - Căn hộ
2. **residents** - Cư dân
3. **vehicles** - Phương tiện
4. **parking_cards** - Thẻ đỗ xe (tháng/quý/năm)
5. **parking_sessions** - Phiên gửi xe (lịch sử vào/ra)
6. **parking_rates** - Bảng giá gửi lượt & thẻ tháng
7. **payments** - Lịch sử thanh toán
8. **alerts** - Cảnh báo (xe blacklist, vi phạm...)
9. **system_settings** - Cấu hình chung (slot bãi, phụ thu, khung giờ đêm...)
10. **app_users** - Tài khoản đăng nhập (admin/guard)

### Views Hữu Ích:

- `current_parked_vehicles` - Xe đang đỗ
- `daily_statistics` - Thống kê theo ngày
- `active_parking_cards` - Thẻ còn hiệu lực
- `expiring_cards` - Thẻ sắp hết hạn
- `apartment_vehicle_summary` - Tổng quan căn hộ

## 🔧 API Functions

### Xe Vào/Ra

```python
from models.db import checkin_vehicle, checkout_vehicle

# Xe vào
result = checkin_vehicle('30A-123.45')
# Returns: {'success': True, 'session_id': 1, 'has_monthly_pass': True, ...}

# Xe ra
result = checkout_vehicle('30A-123.45')
# Returns: {'success': True, 'parking_fee': 15000, 'duration_minutes': 120, ...}
```

### Quản Lý Xe

```python
from models.db import add_vehicle, get_vehicle_by_plate, search_vehicles

# Thêm xe
add_vehicle('30A-123.45', vehicle_type='car', apartment_id=1)

# Tra cứu
vehicle = get_vehicle_by_plate('30A-123.45')

# Tìm kiếm
vehicles = search_vehicles(keyword='30A')
```

### Thống Kê

```python
from models.db import get_current_parking_count, get_revenue_summary

# Đếm xe đang đỗ
count = get_current_parking_count()
# Returns: {'total': 15, 'motorbikes': 10, 'cars': 5}

# Doanh thu
revenue = get_revenue_summary(from_date='2025-10-01', to_date='2025-10-31')
# Returns: {'total_revenue': 5000000, 'total_sessions': 150, ...}
```

## 📁 Cấu Trúc Thư Mục

```
DoAnLienNganh/
├── parking_app/
│   ├── database/
│   │   ├── schema.sql          # Schema database
│   │   ├── init_db.py          # Script khởi tạo
│   │   └── reset_schema.py     # Script reset
│   ├── models/
│   │   ├── db.py               # CRUD functions (580 dòng)
│   │   ├── yolo_model.py       # YOLO detector
│   │   └── ocr.py              # OCR
│   ├── ui/
│   │   ├── scan_tab.py         # Tab quét xe (365 dòng)
│   │   ├── pass_tab.py         # Tab thẻ tháng
│   │   ├── history_tab.py      # Tab lịch sử
│   │   └── stats_tab.py        # Tab thống kê
│   ├── main.py                 # Entry point
│   ├── requirements.txt        # Dependencies
│   └── .env.example            # Config mẫu
├── train_yolo/                 # Training scripts
└── Dataset/                    # Training data
```

## 🐛 Xử Lý Lỗi

### Lỗi: "could not connect to server"
```bash
# Kiểm tra PostgreSQL đang chạy
# Windows: Services → PostgreSQL
# Hoặc khởi động lại service
```

### Lỗi: "password authentication failed"
```bash
# Kiểm tra password trong .env
# Hoặc reset password PostgreSQL
```

### Lỗi: Webcam không mở được
```bash
# Kiểm tra camera đang được dùng bởi app khác
# Thử thay đổi CAMERA_INDEX trong .env
```

### Lỗi: OCR không chính xác
```bash
# Cải thiện ánh sáng
# Đưa biển số gần camera hơn
# Đảm bảo biển số sạch, rõ ràng
```

## 📊 Dữ Liệu Mẫu

Sau khi chạy `reset_schema.py`, bạn có:

### Căn hộ:
- A-1201: Nguyễn Văn A
- A-1202: Trần Thị B
- B-501: Lê Văn C

### Xe:
- 30A-123.45 (Ô tô, A-1201)
- 29B-678.90 (Xe máy, A-1201)
- 51C-111.22 (Ô tô, A-1202)

### Bảng giá:
- Xe máy khách: 5k/h đầu, 3k/h sau
- Ô tô khách: 15k/h đầu, 10k/h sau
- Thẻ tháng xe máy: 150k
- Thẻ tháng ô tô: 1.2M

## 🔐 Bảo Mật

- Mật khẩu database trong `.env` (không commit lên Git)
- Thêm `.env` vào `.gitignore`
- Backup database định kỳ

## 📝 TODO

- [ ] Tối ưu hiệu năng YOLO/EasyOCR cho camera độ phân giải cao
- [ ] Thêm chức năng xuất báo cáo Excel/PDF từ tab Lịch sử & Thống kê
- [ ] Tích hợp barrier tự động theo kết quả nhận diện
- [ ] Mobile app/web portal cho cư dân (đăng ký xe, xem lịch sử)
- [ ] Email/SMS thông báo thẻ sắp hết hạn
- [ ] Dashboard web cho ban quản lý

## 👥 Đóng Góp

Mọi đóng góp đều được hoan nghênh! Vui lòng:
1. Fork repo
2. Tạo branch mới
3. Commit changes
4. Push và tạo Pull Request

## 📄 License

MIT License

## 📞 Liên Hệ

- Email: your-email@example.com
- GitHub: your-github-username

---

**Made with ❤️ for Smart Parking Management**
