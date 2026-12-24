# Trả lời N1

## Số dòng ở các kích thước màn hình

Đếm các mục có cùng tọa độ `y` trong DevTools:

| Danh sách                        | 390 px | 1280 px |
| -------------------------------- | -----: | ------: |
| Điều hướng (`.site-nav ul`)      | 2 dòng |  1 dòng |
| Nhãn giống hoa (`.variety-list`) | 7 dòng |  2 dòng |

## Nguyên nhân bị cuộn ngang

Khi các nhãn flex không được phép xuống hàng, chúng bị ép co trên cùng một hàng; nội dung tràn quá chiều rộng màn hình nên trang cuộn ngang. `flex-wrap: wrap` cho phép nhãn chuyển sang hàng kế tiếp.
