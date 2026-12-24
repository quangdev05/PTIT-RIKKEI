## N2. Nhãn ngày mở cửa và các gian của bảo tàng làng nghề

- Mức: Nâng cao (bắt buộc khi được giao)
- Mức AI: AI-0
- Kiến thức: `flex-flow`, `row-gap` và `column-gap`, `flex-direction: column`, khoảng thừa do lề (Lesson 02)

**Bối cảnh.** Bảo tàng làng nghề Cầu Gỗ có bảy nhãn ngày mở cửa và bốn gian trưng bày. Ở điện thoại, nhãn ngày cần xuống dòng gọn gàng, hai dòng cách nhau xa hơn hai nhãn cùng dòng. Các gian xếp thành cột; trang đang chừa lề dưới ở gian cuối nên khoảng trống trước chân trang bị thừa.

**Giao diện mẫu.** Trang hoàn thành phải trông như ảnh dưới đây (thanh trên cùng của ảnh là tên tab). Ảnh để đối chiếu; yêu cầu chấm vẫn theo đề.

Ở điện thoại (390 px):

![Giao diện mẫu N2, 390 px](mau/mau_390.png)

Ở máy tính (1280 px):

![Giao diện mẫu N2, 1280 px](mau/mau_1280.png)

**Yêu cầu.** Sửa `css/style.css`:

| Bộ chọn | Hiển thị cần có |
|---|---|
| `.visit-days` | Hộp linh hoạt, nhãn nằm theo hàng và tự xuống dòng (viết bằng `flex-flow` hoặc hai thuộc tính riêng); 0.75rem giữa hai dòng, 0.5rem giữa hai nhãn cùng dòng; bỏ vùng đệm trái và dấu đầu dòng |
| `.exhibit-list` | Hộp linh hoạt, các gian xếp thành cột, cách nhau 1rem; mỗi gian không còn lề dưới |

Tệp phát: `N2.zip` (link sẽ gắn trên LMS).

**Đầu vào.** `starter/index.html`, `starter/css/style.css`.

**Đầu ra.** Tệp `css/style.css` đã sửa và `tra_loi.md` ghi số dòng của nhãn ngày ở 390 px và 1280 px, và khoảng từ gian cuối tới mép dưới của `.exhibit-list` trước và sau khi sửa. Đối chiếu: ở 390 px nhãn ngày nằm trên 3 dòng (3, 3, 1 nhãn), ở 1280 px một dòng.

**Tự kiểm.** Trong thư mục `N2`, chạy `python kiem_tra.py`.
