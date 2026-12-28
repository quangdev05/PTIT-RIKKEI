## N1. Hai trang và ba ảnh của câu lạc bộ nhiếp ảnh

- Mức: Nâng cao (bắt buộc khi được giao)
- Mức AI: AI-0
- Kiến thức: thẻ viewport ở mọi trang, ảnh co giãn, khối `min-width: 768px` đổi hướng hộp linh hoạt (Lesson 01, Lesson 02)

**Bối cảnh.** Câu lạc bộ nhiếp ảnh Ống Kính Nhỏ có hai trang dùng chung một tệp CSS. Trên điện thoại, trang ảnh của tháng bị kéo ngang rất xa vì ba ảnh 800 px nằm cạnh nhau; trang lịch đi chụp thì chữ nhỏ li ti dù nội dung chỉ là danh sách.

**Giao diện mẫu.** Trang hoàn thành phải trông như ảnh dưới đây (thanh trên cùng của ảnh là tên tab). Ảnh để đối chiếu; yêu cầu chấm vẫn theo đề.

Trang `index.html` ở điện thoại (390 px):

![Giao diện mẫu N1, index.html, 390 px](mau/mau_390.png)

Trang `index.html` ở máy tính bảng (768 px):

![Giao diện mẫu N1, index.html, 768 px](mau/mau_768.png)

Trang `index.html` ở máy tính (1280 px):

![Giao diện mẫu N1, index.html, 1280 px](mau/mau_1280.png)

Trang `lich-chup.html` ở điện thoại (390 px):

![Giao diện mẫu N1, lich-chup.html, 390 px](mau/mau_lich_chup_390.png)

Trang `lich-chup.html` ở máy tính bảng (768 px):

![Giao diện mẫu N1, lich-chup.html, 768 px](mau/mau_lich_chup_768.png)

Trang `lich-chup.html` ở máy tính (1280 px):

![Giao diện mẫu N1, lich-chup.html, 1280 px](mau/mau_lich_chup_1280.png)

**Yêu cầu.** Sửa hai trang và `css/style.css`:

| Chỗ sửa | Hiển thị cần có |
|---|---|
| Cả hai trang | Có thẻ viewport đúng dòng chuẩn |
| Mọi ảnh | Không rộng hơn hộp chứa, giữ tỷ lệ |
| `.photo-list` dưới 768 px | Mỗi ảnh một dòng, hai ảnh cách nhau 1rem |
| `.photo-list` từ 768 px | Ba ảnh một hàng, rộng bằng nhau, cách nhau 1rem |

Tệp phát: `N1.zip` (link sẽ gắn trên LMS).

**Đầu vào.** `starter/index.html`, `starter/lich-chup.html`, `starter/css/style.css`, `starter/images/`.

**Đầu ra.** Hai trang, `css/style.css` đã sửa và `tra_loi.md` ghi: (1) bề rộng phần tử `html` của `lich-chup.html` ở 390 px trước và sau khi sửa (rê chuột lên `html` trong Elements); (2) bề rộng mỗi ảnh ở 390, 768, 1280 px. Đối chiếu: ảnh rộng 358 px ở 390 px, 234.7 px ở 768 px.

**Tự kiểm.** Trong thư mục `N1`, chạy `python kiem_tra.py`.
