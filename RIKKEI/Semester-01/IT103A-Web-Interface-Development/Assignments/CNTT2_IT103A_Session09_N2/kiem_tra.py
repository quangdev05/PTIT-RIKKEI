"""Bài N2 - kiểm cấu trúc.  Chạy:  python kiem_tra.py   (kiểm starter/index.html và starter/css/style.css)
Kiểm thư mục khác:  python kiem_tra.py duong/dan/index.html
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "cong_cu"))
try:
    from kiem_css import BaiKiemCss
except ImportError:
    sys.exit("Không thấy cong_cu/kiem_css.py và cong_cu/kiem_html.py. Giữ nguyên thư mục cong_cu nằm cạnh thư mục bài tập.")

k = BaiKiemCss(__file__, "N2")
k.bo_khung(tieu_de="Bảo tàng làng nghề Cầu Gỗ")
k.dong_the()
k.long_nhau()
k.khong_dung_s05()
k.co_tep_css()
k.lien_ket_css()
k.khong_css_trong_trang()
k.nhom("Tệp css/style.css")
k.kiem_tep_css_s10()
k.nhom("Nhãn ngày mở cửa")
k.hop_linh_hoat(".visit-days", "Danh sách ngày mở cửa là hộp linh hoạt, có đúng bảy nhãn", con="li", so_con=7)
k.hop_huong_dong(".visit-days", "Nhãn xếp theo hàng ngang và tự xuống dòng (flex-flow: row wrap, hoặc hai thuộc tính riêng)", huong="row", dong="wrap")
k.kiem_gap_s09(".visit-days", "Khoảng cách: 0.75rem giữa hai dòng, 0.5rem giữa hai nhãn cùng dòng", hang="0.75rem", cot="0.5rem")
k.danh_sach_dat_lai(".visit-days", "Danh sách ngày bỏ vùng đệm trái và dấu đầu dòng")
k.nhom("Các gian trưng bày")
k.hop_linh_hoat(".exhibit-list", "Danh sách gian trưng bày là hộp linh hoạt, có đúng bốn mục", con="li", so_con=4)
k.hop_huong_dong(".exhibit-list", "Các gian xếp thành cột dọc (flex-direction: column)", huong="column")
k.kiem_gap_s09(".exhibit-list", "Khoảng cách giữa hai gian là 1rem (gap)", hang="1rem")
k.khong_le_giua_con(".exhibit-list", "Mỗi gian không còn lề dưới (khoảng cách do gap, không thừa ở gian cuối)")
k.ket_luan()
