# S10-B09 [Xuất sắc] Trang chủ cửa hàng Len Ấm Tay bằng Flexbox

- Mức độ: Xuất sắc (EXCELLENT) · Thời gian dự kiến: 90 phút, chia 3 lượt · Mức AI: phần chính AI-0 (tự làm, không nhờ AI viết mã, không nhờ AI tìm lỗi); phần mở rộng AI-2 kèm nhật ký
- Kiến thức: Session 01, 03 (thẻ ngữ nghĩa, ảnh, danh sách, liên kết), Session 05 (màu, chữ, bộ chọn, Google Fonts), Session 07 (mô hình hộp, `rem`, định vị), Session 09 (Flexbox)

Tệp phát: `S10_B09.zip`, giải nén rồi mở thư mục `S10_B09/bai_09` (link tải gắn trên LMS)

## 1. Bối cảnh

Ba bạn sinh viên đan len vào buổi tối và bán cho bạn bè trong ký túc xá dưới tên Len Ấm Tay. Đến nay đơn nhận qua tin nhắn, ảnh gửi lẻ từng tấm. Nhóm muốn một trang chủ có menu, sáu sản phẩm đan tay xếp gọn trên cả điện thoại lẫn máy tính, và chân trang ghi cách giặt len, cách liên hệ. Bạn dựng cả trang (HTML và CSS) từ bản bàn giao ở mục 3. Cửa hàng và mọi tên trong bài là hư cấu.

## 2. Bạn nhận được

- `starter/index.html`: bộ khung tối thiểu.
- `starter/noi_dung.txt`: toàn bộ câu chữ của trang (phần mở rộng ở cuối tệp).
- `starter/images/`: sáu ảnh sản phẩm 480 x 360.
- `kiem_tra.py`: script tự kiểm (cần thư mục `cong_cu` nằm cạnh `bai_09`).
- `mau/`: ảnh mẫu phần chính (`mau_390.png`, `mau_768.png`, `mau_1280.png`) và phần mở rộng (`mo_rong_390.png`, `mo_rong_768.png`, `mo_rong_1280.png`).

## 3. Việc cần làm

**Chia lượt làm.** Bài dài nên làm thành 3 lượt, mỗi lượt không quá 30 phút; xong lượt nào lưu lại lượt đó, nghỉ rồi làm tiếp. Phần mở rộng là tùy chọn, không tính trong 90 phút.

| Lượt | Phút | Làm | Dừng được khi |
|---|---|---|---|
| 1 | 30 | Bước 1 đến 4: viết `index.html` | Trình kiểm W3C 0 lỗi, đủ câu chữ của `noi_dung.txt` |
| 2 | 30 | Bước 5, phần 1: nhúng phông, bộ nhận diện, phần đầu trang, lưới sản phẩm | Phần đầu trang và lưới giống ảnh mẫu ở 1280 px |
| 3 | 30 | Bước 5, phần 2: nhãn Mới, chân trang, tự kiểm | Script đạt hết, không cuộn ngang ở 390 px |

Dựng trang chứa đủ nội dung của `starter/noi_dung.txt`, không đổi câu chữ, theo đúng thứ tự trong tệp. Dự án gồm `index.html`, `css/style.css`, `images/`.

1. Phần đầu trang (`header`): logo là liên kết, thanh điều hướng (`nav` chứa danh sách không thứ tự ba liên kết), nút giỏ hàng là liên kết. Ba phần tử này là ba con trực tiếp của `header`.
2. Nội dung chính (`main`): tiêu đề trang, đoạn giới thiệu, rồi mục "Đồ len mới đan" (`section` có `id="san-pham"`): tiêu đề mục và một `div` chứa sáu thẻ sản phẩm. Mỗi thẻ là một `article`: ảnh, nhãn "Mới" (đoạn văn, chỉ hai thẻ có), tên sản phẩm (`h3`), giá (đoạn văn).
3. Chân trang (`footer`): một `div` chứa ba cột, mỗi cột là một `section` có `id` như `noi_dung.txt` và tiêu đề `h2`; cuối chân trang là một đoạn văn.
4. Tên lớp lấy từ cột "Lớp" của bản thiết kế dưới đây. Không dùng `id` để định kiểu (các `id` chỉ là đích của liên kết trong trang).
5. Viết `css/style.css` theo bản thiết kế dưới đây.

Bảng màu (đã tính tương phản theo W3C):

| Tên màu | Mã | Dùng cho | Tương phản |
|---|---|---|---|
| Nền trang | `#fbf7f2` | nền cả trang | |
| Chữ chính | `#2d2424` | chữ thân bài, liên kết menu, chữ nút giỏ hàng | 14,17 : 1 trên nền trang |
| Đỏ len (màu chính) | `#7a2e3b` | logo, tiêu đề, nền nhãn Mới | 8,63 : 1 trên nền trang |
| Trắng | `#ffffff` | nền phần đầu trang, nền thẻ, chữ nhãn Mới, tiêu đề cột chân trang | 9,20 : 1 trên đỏ len |
| Viền | `#e6d9cc` | viền dưới phần đầu trang, viền thẻ | |
| Xanh rêu | `#3f6b4f` | giá | 6,13 : 1 trên trắng |
| Vàng len | `#f2c879` | nền nút giỏ hàng, liên kết ở chân trang | chữ chính trên vàng 9,58 : 1; vàng trên nền chân trang 8,15 : 1 |
| Nền chân trang | `#3b2f2f` | nền chân trang | |
| Chữ chân trang | `#f3e9dc` | chữ thường ở chân trang | 10,71 : 1 |

Phông (Google Fonts, có bộ ký tự tiếng Việt; nhúng đúng ba kiểu chữ):

| Họ phông | Độ đậm | Dùng cho | Danh sách phông dự phòng |
|---|---|---|---|
| Playfair Display | 700 | logo, tiêu đề trang, tiêu đề mục, tên sản phẩm, tiêu đề cột | `'Playfair Display', Georgia, serif` |
| Inter | 400, 700 | mọi chữ còn lại | `Inter, Arial, sans-serif` |

Các thành phần (cỡ chữ ghi bằng `rem`, khoảng cách bằng px; ô trống: giữ kiểu kế thừa hoặc kiểu của trình duyệt):

| Lớp hoặc bộ chọn | Xếp | Hộp | Chữ, màu |
|---|---|---|---|
| `*` | | cách tính kích thước `border-box` | |
| `body` | | lề 0 | Inter 1rem, dòng cao 1.6, chữ chính, nền trang |
| `h1, h2, h3` | | | Playfair Display, đỏ len |
| `.site-header` | hàng ngang, xuống dòng khi hết chỗ; logo sát trái, nút giỏ hàng sát phải, menu ở giữa; căn giữa theo chiều dọc; khoảng cách 16px | đệm 16px trên dưới, 20px trái phải; viền dưới 1px nét liền màu viền; nền trắng | |
| `.logo` | | | Playfair Display 1.5rem, 700, bỏ gạch chân, đỏ len |
| `.main-nav ul` | hàng ngang, khoảng cách 20px | lề 0, đệm 0, bỏ dấu chấm đầu dòng | |
| `.main-nav a` | | | 700, bỏ gạch chân, chữ chính |
| `.cart-link` | | đệm 8px 16px, bo góc 6px | 700, bỏ gạch chân, chữ chính trên nền vàng len |
| `main` | | đệm 24px 20px | |
| `.product-grid` | hàng ngang, xuống dòng khi hết chỗ, khoảng cách 20px | | |
| `.product-card` | co giãn: kích thước cơ sở 300px, hệ số giãn 1, hệ số co 1; là điểm tựa của nhãn Mới | đệm 12px, viền 1px nét liền màu viền, bo góc 10px, nền trắng | |
| `.product-card img` | | rộng 100%, cao auto | |
| `.badge` (nhãn Mới) | định vị tuyệt đối, cách mép trên và mép trái của thẻ 20px | lề 0, đệm 2px 10px, bo góc 12px | 0.8125rem, 700, chữ trắng trên nền đỏ len |
| `.product-name` | | lề 8px 0 4px | 1.125rem |
| `.product-price` | | lề 0 | 700, xanh rêu |
| `.site-footer` | | đệm 32px 20px | chữ chân trang trên nền chân trang |
| `.footer-columns` | hàng ngang, xuống dòng khi hết chỗ, khoảng cách 24px | | |
| `.footer-col` | co giãn: kích thước cơ sở 200px, hệ số giãn 1, hệ số co 1 | | |
| `.footer-col h2` | | lề 0 0 8px | 1.125rem, trắng |
| `.footer-col a` | | | vàng len |
| `.copyright` | | lề 24px 0 0 | 0.875rem, căn giữa |

**Nhãn Mới (`.badge`)** dùng `position: absolute` với điểm tựa là thẻ mang `position: relative`: kiến thức ở Session 07 Lesson 03 (định vị phần tử), đã luyện ở bài S08-B05. Quên cách làm thì mở lại hai chỗ đó.

**Cú pháp cho dòng "rộng 100%, cao auto".** Viết hai khai báo trong cùng một quy tắc: `width: 100%;` cho ảnh rộng bằng vùng nội dung của hộp chứa nó, `height: auto;` để trình duyệt tự tính chiều cao theo tỷ lệ của ảnh. Ví dụ (không thuộc bài):

```css
.avatar img {
  width: 100%;
  height: auto;
}
```

Với ví dụ này, ảnh gốc 480 x 360 nằm trong hộp rộng 240 px sẽ hiện 240 x 180. Thiếu `height: auto`, ảnh vẫn cao 360 px theo thuộc tính `height` trong HTML nên bị méo.

Yêu cầu kỹ thuật:

- Chỉ dùng kiến thức tới Session 09. Không `float`, không bảng để dàn trang, không media query, không Grid, không `!important`, không bộ chọn theo `id`, không CSS nội tuyến, không thẻ `style`, không JavaScript, không thư viện ngoài (trừ Google Fonts); không thẻ và thuộc tính chưa học.
- Quy ước mã của môn: thụt lề 2 khoảng trắng; thẻ không rỗng nào cũng có thẻ đóng; tên tệp viết thường không dấu; tên lớp tiếng Anh viết thường nối bằng gạch ngang; một khai báo một dòng có dấu chấm phẩy; màu HEX viết thường; thứ tự trong một quy tắc: bố cục, hộp, chữ, màu.
- Làm ngay trong thư mục `starter`.

**Phần mở rộng (tùy chọn, Mức AI: AI-2).** Nhóm muốn thêm ba cam kết (cuối `noi_dung.txt`) ngay sau đoạn giới thiệu, trước mục "Đồ len mới đan": ba cam kết nằm một hàng trên máy tính, tự xuống dòng trên điện thoại, mỗi cam kết là một ô nền trắng có vạch đỏ len bên trái. Đặt tên lớp `promise-list` cho danh sách và `promise-item` cho từng mục.

- Được nhờ một trợ lý AI viết phần mã của mục này. Bạn chịu trách nhiệm về kết quả: phần mới chỉ dùng kiến thức tới Session 09, theo quy ước mã của môn, không làm đổi bố cục của phần đã có.
- Kiểm phần AI viết bằng script, trình kiểm W3C, chế độ thiết bị ở ba bề rộng, rồi ghi tệp `nhat_ky.md` (đặt cạnh `index.html`), ít nhất 3 dòng, trong đó ít nhất 1 dòng "Sửa" hoặc "Loại bỏ" nếu AI viết điều không hợp phạm vi (ví dụ `float`, media query, bề rộng cố định, `!important`, màu ngoài bảng màu):

| Đoạn mã AI viết | Quyết định | Lý do | Bằng chứng |
|---|---|---|---|
| Quy tắc `.promise-list` | Giữ | Hộp linh hoạt đặt ở phần tử cha, có xuống dòng và khoảng cách | Đo ở 390 px: ba cam kết thành ba dòng, không cuộn ngang |
| ... | Giữ, Sửa hoặc Loại bỏ | ... | Thông báo của công cụ, số đo ở một bề rộng cụ thể, tỷ lệ tương phản |

- Cuối `nhat_ky.md` ghi câu lệnh bạn đã gửi cho AI.
- Script vẫn phải đạt hết khi có phần mới; không làm phần này thì không mất điểm phần chính.

## 4. Kết quả mong đợi

Ví dụ để tự soát (đo trên lời giải mẫu, trình duyệt nhân Chromium 157):

| Điều cần soát | Kết quả đúng |
|---|---|
| Chế độ thiết bị 390 px | Mỗi thẻ sản phẩm một dòng; ba cột chân trang mỗi cột một dòng; ba liên kết menu một dòng; không cuộn ngang |
| Bề rộng 768 px | Hai thẻ mỗi dòng (ba dòng); ba cột chân trang một hàng |
| Bề rộng 1280 px | Ba thẻ mỗi dòng (hai dòng), rộng bằng nhau, cách nhau 20 px; logo sát trái, nút giỏ hàng sát phải, chữ ba khối thẳng một đường |
| Nhãn "Mới" ở cả ba bề rộng | Nằm trong thẻ của nó, cách mép trên và mép trái của thẻ 20 px |
| Ảnh sản phẩm | Rộng bằng vùng nội dung của thẻ, giữ tỷ lệ 4 : 3 |
| Rendered Fonts của logo và của một giá | Playfair Display; Inter (phông tải từ mạng) |

`python kiem_tra.py` báo mọi mục đạt. Ảnh để đối chiếu; yêu cầu chấm vẫn theo đề.

Ở điện thoại (390 px):

![Giao diện mẫu, 390 px](mau/mau_390.png)

Ở máy tính bảng (768 px):

![Giao diện mẫu, 768 px](mau/mau_768.png)

Ở máy tính (1280 px):

![Giao diện mẫu, 1280 px](mau/mau_1280.png)

Phần mở rộng, ở điện thoại (390 px):

![Giao diện mẫu phần mở rộng, 390 px](mau/mo_rong_390.png)

Phần mở rộng, ở máy tính bảng (768 px):

![Giao diện mẫu phần mở rộng, 768 px](mau/mo_rong_768.png)

Phần mở rộng, ở máy tính (1280 px):

![Giao diện mẫu phần mở rộng, 1280 px](mau/mo_rong_1280.png)

## 5. Tự kiểm trước khi nộp

1. Script: chạy `python kiem_tra.py`; sửa tới khi mọi mục đạt.
2. Trình kiểm W3C cho `index.html` (`https://validator.w3.org/nu/`, "file upload"): không lỗi, không cảnh báo; trình kiểm CSS cho `css/style.css` (`https://jigsaw.w3.org/css-validator/`, "by file upload"): không lỗi.
3. DevTools: các dòng của bảng mục 4; tương phản bằng ô màu trong ngăn Styles.
4. Chế độ thiết bị 390 px, rồi 768 px, rồi 1280 px.

Cách mở Terminal để chạy script:

1. VS Code: File > Open Folder, chọn thư mục `bai_09`.
2. Chọn Terminal > New Terminal.
3. Gõ `python kiem_tra.py` rồi Enter. Windows báo không có `python` thì thử `py kiem_tra.py`; macOS thử `python3 kiem_tra.py`.

Lỗi thường gặp:

- Thẻ thiếu `position: relative`: nhãn Mới bay ra ngoài thẻ.
- Thẻ `flex: 1` (kích thước cơ sở 0%) hoặc `width: 300px` thay cho co giãn: số thẻ mỗi dòng sai, dòng chưa lấp kín.
- `display: flex` cho `nav` thay cho danh sách; ảnh thiếu `height: auto`.

## 6. Nộp bài

Đẩy thư mục bài lên kho GitHub tên `[Tên lớp]_IT104_S10_B09` (ví dụ `CNTT1_IT104_S10_B09`). Ở gốc kho có thư mục `starter` gồm `index.html`, `css/style.css`, `images/`, và `nhat_ky.md` nếu có làm phần mở rộng. Dán link kho vào ô nộp bài trên LMS. Mở kho công khai hoặc cấp quyền xem cho giảng viên.

Bài được chấm thêm bằng một bộ kiểm của giảng viên không công bố (quy tắc nào thật sự thắng, nhãn Mới đúng góc thẻ, số thẻ và số cột mỗi dòng ở 390, 768, 1280 px, thẻ cùng dòng rộng bằng nhau, ảnh giữ tỷ lệ, không tràn mép phải, phông và tương phản, câu chữ giữ nguyên).
