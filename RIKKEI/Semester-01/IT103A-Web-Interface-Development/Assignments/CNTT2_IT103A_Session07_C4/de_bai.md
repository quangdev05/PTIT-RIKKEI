## C4. Nhãn "Còn ít chỗ" và phần đầu trang dính của bến tàu

- Mức: Cơ bản (bắt buộc khi được giao)
- Mức AI: AI-0
- Kiến thức: `position: relative` làm điểm tựa, `absolute` kèm tọa độ, `sticky`, `z-index` nhỏ (Lesson 03)

**Bối cảnh.** Bến tàu Đảo Cát đăng lịch tàu cao tốc lên trang. Nhãn "Còn ít chỗ" đang là một dòng chữ đỏ nằm trên tên chuyến, đẩy cả thẻ dài ra; khách cuộn xuống xem giá thì mất thanh điều hướng, muốn sang mục Lưu ý phải cuộn ngược lên. Quản lý bến muốn nhãn nằm gọn ở góc thẻ và phần đầu trang luôn ở mép trên màn hình.

**Giao diện mẫu.** Trang hoàn thành phải trông như ảnh dưới đây (thanh trên cùng của ảnh là tên tab). Ảnh để đối chiếu; yêu cầu chấm vẫn theo đề.

Ở điện thoại (390 px):

![Giao diện mẫu C4, 390 px](mau/mau_390.png)

Ở máy tính (1280 px):

![Giao diện mẫu C4, 1280 px](mau/mau_1280.png)

**Yêu cầu.** Thêm khai báo vào ba quy tắc có sẵn trong `css/style.css`:

| Bộ chọn | Hiển thị cần có |
|---|---|
| `.trip` | Làm điểm tựa cho nhãn, thẻ không dời khỏi chỗ cũ |
| `.seat-tag` | Ở góc trên bên phải thẻ, cách viền trên và viền phải 0.75rem; không còn lề mặc định của đoạn văn |
| `header` | Dính ở mép trên khi cuộn; nằm trên các thẻ khi thẻ trôi qua (thứ tự lớp là một số nhỏ, không quá 100) |

Không dùng `position: absolute` cho khối nào khác. Ở 390 px, nhãn không được đè lên chữ của tên chuyến.

Tệp phát: `C4.zip` (link sẽ gắn trên LMS).

**Đầu vào.** `starter/index.html`, `starter/css/style.css`.

**Đầu ra.** Tệp `css/style.css` đã sửa. Kiểm ở 390 px và 1280 px:

| Kiểm | Kết quả mong đợi |
|---|---|
| Nhãn của chuyến sáng sớm, chuyến chiều | Cách viền trên và viền phải của thẻ 12 px; tên chuyến lên sát đầu thẻ |
| Nhãn và tên chuyến ở 390 px | Nhãn không đè lên chữ của tên chuyến (đọc được cả hai) |
| Cuộn 600 px | Phần đầu trang vẫn ở mép trên (`top: 0`), các thẻ trôi bên dưới, không đè lên liên kết |
| Chuột phải vào "Chuyến tàu" khi đang cuộn, chọn Kiểm tra | Phần tử được chọn là liên kết trong `nav`, không phải thẻ chuyến tàu |

**Tự kiểm.** Trong thư mục `C4`, chạy `python kiem_tra.py`.
