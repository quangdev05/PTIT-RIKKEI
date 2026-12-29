# S12-B04 [Trung bình] Khung lọc ẩn, lưới một cột và nút Thêm vào giỏ cho Góc Phím Chuột

- Mức độ: Trung bình (MEDIUM) · Thời gian dự kiến: 20 phút · Mức AI: AI-0 (tự làm, không nhờ AI viết mã, không nhờ AI tìm lỗi)
- Kiến thức: lưới `flex-wrap`, kích thước cơ sở 100%; `display: none` (Session 09 Lesson 03; Session 11 Lesson 03)

Tệp phát: `S12_B04.zip`, giải nén rồi mở thư mục `S12_B04/bai_04` (link tải gắn trên LMS)

## 1. Bối cảnh

Góc Phím Chuột là quầy phụ kiện máy tính của hai sinh viên ở ký túc xá khu B. Phần đầu trang trên điện thoại đã gọn và dễ bấm. Phần dưới thì chưa: khung lọc chiếm cả màn hình trước khi khách thấy sản phẩm, nút "Thêm vào giỏ" nhỏ, bấm hay trượt. Việc của bạn: trên điện thoại khung lọc không hiện (khách xem sản phẩm trước), tám thẻ xếp một cột rộng hết bề ngang, mỗi thẻ có nút "Thêm vào giỏ" cao từ 44 px. Cửa hàng, sản phẩm, giá đều là hư cấu.

## 2. Bạn nhận được

- `starter/index.html`: trang đủ nội dung, tên lớp, thẻ viewport.
- `starter/css/style.css`: Bộ nhận diện, quy tắc ảnh, và quy tắc gốc của phần đầu trang (xếp dọc, vùng chạm). Giữ nguyên, viết tiếp ở cuối tệp.
- `starter/images/`: 8 ảnh sản phẩm.
- `ban_giao_thiet_ke/thiet_ke.md`: bản bàn giao ba khung. Bài này dùng mục 4. Chỉ đọc.
- `kiem_tra.py`: script tự kiểm (cần thư mục `cong_cu` nằm cạnh `bai_04`).

## 3. Việc cần làm

**Ẩn một vùng: `display: none`.** Giá trị `none` làm trình duyệt **không vẽ phần tử và mọi phần tử con của nó**, không giữ chỗ: phần nội dung phía sau dồn lên. Khung lọc vẫn nằm trong HTML (không xóa), chỉ không hiện ở bề rộng nhỏ.

**Lưới một cột.** Lưới vẫn là hộp linh hoạt xuống dòng, khoảng cách 16 px; mỗi thẻ có kích thước cơ sở 100% (một thẻ đã lấp cả dòng nên thẻ sau xuống dòng), hệ số giãn 1, hệ số co 1: `flex: 1 1 100%;`.

Viết năm quy tắc gốc (ngoài mọi khối `@media`) theo các dòng của mục 4 trong `thiet_ke.md`:

1. `main` theo dòng nội dung chính.
2. `.filter-panel` theo dòng Filter Panel.
3. `.product-grid` theo dòng Product Grid.
4. `.product-card` theo dòng Product Card.
5. `.add-link` theo dòng Add Link. Trong mỗi quy tắc, phần bố cục (`display`, `flex`) đứng đầu, rồi hộp, chữ, màu.

## 4. Kết quả mong đợi

- Ở 390 px: khung lọc ẩn; một thẻ mỗi dòng (tám dòng), mỗi thẻ rộng 358 px, ảnh 332 x 249 px; nút Thêm vào giỏ cao 45,6 px.
- Ở 1280 px trang vẫn một cột (chưa có khối `@media` nào): thẻ rộng 1248 px, ảnh giữ cỡ gốc 480 x 360 px. Như vậy là đúng với bài này.
- `python kiem_tra.py 3` báo mọi mục đạt.

## 5. Tự kiểm trước khi nộp

1. Chạy `python kiem_tra.py 3`.
2. Trình kiểm W3C cho `index.html` (`https://validator.w3.org/nu/`, "file upload") và trình kiểm CSS cho `css/style.css` (`https://jigsaw.w3.org/css-validator/`, "by file upload"): không lỗi.
3. Chế độ thiết bị 390 px: khung lọc không hiện; một thẻ mỗi dòng; rê chuột lên nút "Thêm vào giỏ" đọc chiều cao. Không phải cuộn ngang.

Cách mở Terminal để chạy script:

1. VS Code: File > Open Folder, chọn thư mục `bai_04`.
2. Chọn Terminal > New Terminal.
3. Gõ lệnh rồi Enter. Windows báo không có `python` thì thử `py kiem_tra.py 3`; macOS thử `python3 kiem_tra.py 3`.

Lỗi thường gặp:

- Quên ẩn khung lọc: ở 390 px khung lọc cao khoảng 495 px chen phía trên lưới.
- `flex: 1;` cho thẻ: kích thước cơ sở thành 0%, các thẻ chen nhau; ở 390 px các dòng có 3, 3, 2 thẻ, ảnh còn rất nhỏ.
- Giữ `flex: 1 1 240px` như trang Session 10: một cột ở 390 px nhưng số thẻ mỗi dòng ở bề rộng lớn không theo bản vẽ. Script báo "kích thước cơ sở thắng là 240px".

## 6. Nộp bài

Đẩy thư mục bài lên kho GitHub tên `[Tên lớp]_IT104_S12_B04` (ví dụ `CNTT1_IT104_S12_B04`). Ở gốc kho có thư mục `starter` gồm `index.html`, `css/style.css`, `images/`. Dán link kho vào ô nộp bài trên LMS. Mở kho công khai hoặc cấp quyền xem cho giảng viên.
