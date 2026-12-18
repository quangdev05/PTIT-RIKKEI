## C2. Thông báo tạm ngừng cấp nước của chung cư

- Mức: Cơ bản (bắt buộc khi được giao)
- Mức AI: AI-0
- Kiến thức: `color`, `background-color`, mã HEX, `rgba()`, các thuộc tính chữ, kế thừa (Lesson 02)

**Bối cảnh.** Ban quản lý chung cư Hoa Sứ đăng thông báo ngừng cấp nước lên trang web. Trang hiện bằng kiểu mặc định: chữ nhỏ, dòng sít, khung giờ quan trọng lẫn vào đoạn văn. Nhiều cư dân lớn tuổi đọc trên điện thoại và bỏ sót giờ cắt nước.

**Giao diện mẫu.** Trang hoàn thành phải trông như ảnh dưới đây (thanh trên cùng của ảnh là tên tab). Ảnh để đối chiếu; yêu cầu chấm vẫn theo đề.

Ở điện thoại (390 px):

![Giao diện mẫu C2, 390 px](mau/mau_390.png)

Ở máy tính (1280 px):

![Giao diện mẫu C2, 1280 px](mau/mau_1280.png)

**Yêu cầu.** Viết các quy tắc trong `css/style.css` (trang đã nối sẵn), đúng bộ chọn ở bảng. Không sửa nội dung HTML.

| Bộ chọn | Hiển thị cần có |
|---|---|
| `body` | Phông Arial, dự phòng là họ chung không chân; cỡ 16 px; dòng cao 1,6 lần cỡ chữ; chữ `#2e2e2e`; nền `#fdfaf3` |
| `h1` | Cỡ 28 px; màu `#0e5a6d`; hiện chữ in hoa (mã HTML giữ nguyên chữ thường) |
| `strong` | Màu `#a3271c` |
| `blockquote` | Chữ nghiêng; nền là màu `#0e5a6d` với độ trong suốt 0,1 |
| `footer` | Cỡ 14 px; màu `#5b5b5b`; căn giữa |

Độ trong suốt viết bằng `rgba(14, 90, 109, 0.1)`. Viết `#0e5a6d1a` (HEX 8 chữ số, alpha 26/255 ≈ 0,102) cũng được chấp nhận.

Tệp phát: `C2.zip` (link sẽ gắn trên LMS).

**Đầu vào.** `starter/index.html`, `starter/css/style.css`.

**Đầu ra.** Tệp `css/style.css`. Một số kiểu tính toán đo được (ngăn Computed):

| Phần tử | Kiểu tính toán |
|---|---|
| Đoạn văn đầu `main` | `line-height: 25.6px`, `color: rgb(46, 46, 46)` |
| Dòng ở chân trang | `font-size: 14px`, `line-height: 22.4px` |
| `blockquote` | `background-color: rgba(14, 90, 109, 0.1)` |

**Tự kiểm.** Trong thư mục `C2`, chạy `python kiem_tra.py` (macOS, Linux: `python3 kiem_tra.py`).
