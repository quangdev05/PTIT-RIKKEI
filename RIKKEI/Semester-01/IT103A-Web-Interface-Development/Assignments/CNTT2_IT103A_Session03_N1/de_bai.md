## N1. Phiếu đăng ký ở ký túc xá học kỳ hè

- Mức: Nâng cao (bắt buộc khi được giao)
- Mức AI: AI-0
- Kiến thức: nút chọn một, ô đánh dấu, danh sách thả xuống, vùng văn bản, nút nhập lại (Lesson 02)

**Bối cảnh.** Mùa hè ký túc xá chỉ mở ba nhà. Năm ngoái sinh viên gõ tay "phòng 4 hay 6 gì cũng được", "nhà B hoặc C", máy chủ không xếp phòng tự động được. Phòng quản lý đã viết xong máy chủ, chỉ nhận đúng các tên trường và giá trị dưới đây; giá trị khác bị bỏ qua.

**Giao diện mẫu.** Trang hoàn thành phải trông như ảnh dưới đây (thanh trên cùng của ảnh là tên tab). Ảnh để đối chiếu; yêu cầu chấm vẫn theo đề.

Ở điện thoại (390 px):

![Giao diện mẫu N1, 390 px](mau/mau_390.png)

Ở máy tính (1280 px):

![Giao diện mẫu N1, 1280 px](mau/mau_1280.png)

**Yêu cầu.** Thêm vào phiếu trong `starter/index.html`, mỗi ô có nhãn:

| Phần | Tên trường | Giá trị gửi đi (chữ hiện ra) | Quy tắc |
|---|---|---|---|
| Loại phòng | `loai_phong` | `phong_4` (Phòng 4 người), `phong_6` (Phòng 6 người) | Chọn đúng một, bắt buộc |
| Khu nhà | `khu_nha` | `nha_a`, `nha_b`, `nha_c` (Nhà A, B, C) | Chọn trong danh sách |
| Tiện ích muốn dùng | `tien_ich` | `may_giat` (Máy giặt chung), `tu_lanh` (Tủ lạnh chung), `de_xe` (Chỗ để xe đạp) | Chọn bao nhiêu cũng được |
| Ghi chú | `ghi_chu` | chữ tự do, nhiều dòng | Tối đa 150 ký tự |

Thêm nút "Nhập lại" cạnh nút "Gửi phiếu". Nhóm "Loại phòng" và nhóm "Tiện ích muốn dùng" được phép bọc trong `fieldset` có `legend` là tên nhóm; không bắt buộc.

Tệp phát: `N1.zip` (link sẽ gắn trên LMS).

**Đầu vào.** `starter/index.html` (đã có họ tên, mã sinh viên, nút gửi).

**Đầu ra.** Tệp `index.html`. Ví dụ kết quả:

| Thao tác | Kết quả |
|---|---|
| Chọn Phòng 6 người, Nhà B, đánh dấu máy giặt và chỗ để xe, gửi | Thân yêu cầu có `loai_phong=phong_6&khu_nha=nha_b&tien_ich=may_giat&tien_ich=de_xe` (thanh địa chỉ không hiện; muốn tự nhìn chuỗi này, tạm đổi `post` thành `get`, gửi một lần, đọc thanh địa chỉ, rồi đổi lại `post`) |
| Không chọn loại phòng, gửi | Bị chặn, con trỏ ở nút "Phòng 4 người" |
| Bấm "Nhập lại" | Không gửi gì; các nút bỏ chọn, khu nhà về Nhà A |

**Tự kiểm.** Trong thư mục `N1`, chạy `python kiem_tra.py`.
