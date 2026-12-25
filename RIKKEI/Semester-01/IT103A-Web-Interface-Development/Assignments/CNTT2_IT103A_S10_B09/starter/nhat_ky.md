# Nhật ký phần mở rộng

| Đoạn mã AI viết         | Quyết định | Lý do                                                         | Bằng chứng                                                                                                  |
| ----------------------- | ---------- | ------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------- |
| Quy tắc `.promise-list` | Giữ        | Dùng Flexbox, có xuống dòng và khoảng cách giữa các cam kết.  | `starter/css/style.css` đặt `display: flex`, `flex-wrap: wrap`, `gap: 16px`; script cấu trúc đạt 88/88 mục. |
| Quy tắc `.promise-item` | Giữ        | Mỗi cam kết có nền trắng và vạch đỏ len bên trái như yêu cầu. | `starter/css/style.css` đặt `background-color: #ffffff` và `border-left: 4px solid #7a2e3b`.                |
| Ba mục cam kết          | Giữ        | Nội dung nằm sau đoạn giới thiệu, trước mục sản phẩm.         | `starter/index.html` có ba `.promise-item` trong `.promise-list` trước `section#san-pham`.                  |

## Câu lệnh đã gửi cho AI

“Hoàn thiện bài tập trang chủ Len Ấm Tay trong thư mục starter theo de_bai.md và các ảnh mẫu. Dùng đúng nội dung noi_dung.txt, HTML ngữ nghĩa và CSS Flexbox theo thông số đề bài; thêm phần mở rộng ba cam kết sau đoạn giới thiệu với lớp promise-list và promise-item. Không dùng media query, Grid, JavaScript, float, !important, CSS nội tuyến hoặc màu ngoài bảng màu.”
