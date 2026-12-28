"""Bài N1 - kiểm cấu trúc.  Chạy:  python kiem_tra.py   (kiểm starter/index.html và starter/css/style.css)
Kiểm thư mục khác:  python kiem_tra.py duong/dan/index.html
Script đọc mã như đã viết. Bố cục thật (số phần tử mỗi dòng, bề rộng, cuộn ngang) xem bằng chế độ thiết bị của trình duyệt.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "cong_cu"))
try:
    from kiem_css import BaiKiemCss
except ImportError:
    sys.exit("Không thấy cong_cu/kiem_css.py và cong_cu/kiem_html.py. Giữ nguyên thư mục cong_cu nằm cạnh thư mục bài tập.")

k = BaiKiemCss(__file__, "N1")
k.bo_khung(tieu_de="Câu lạc bộ nhiếp ảnh Ống Kính Nhỏ")
k.dong_the()
k.long_nhau()
k.khong_dung_s05()
k.co_tep_css()
k.lien_ket_css()
k.khong_css_trong_trang()
k.lien_ket_trong_trang()
k.khong_css_trong_trang("lich-chup.html")
k.lien_ket_css("lich-chup.html")
k.nhom("Tệp css/style.css")
k.kiem_tep_css_s11(cac_trang=("lich-chup.html",))
k.nhom("Thẻ viewport ở cả hai trang")
k.the_viewport_s11()
k.the_viewport_s11("lich-chup.html")
k.nhom("Ảnh")
k.anh_giu_cho_s11()
k.anh_co_gian_s11()
k.nhom("Ba ảnh của tháng")
k.uu_tien_dien_thoai_s11()
k.diem_ngat_s11()
k.khoi_sau_goc_s11()
k.hop_linh_hoat(".photo-list", "Danh sách ảnh là hộp linh hoạt, có đúng ba mục", con="li", so_con=3)
k.danh_sach_dat_lai(".photo-list", "Danh sách ảnh bỏ vùng đệm trái và dấu đầu dòng")
with k.be_rong(390):
    k.hop_huong_dong(".photo-list", "Ở 390 px mỗi ảnh một dòng (xếp cột)", huong="column")
    k.kiem_gap_s09(".photo-list", "Ở 390 px hai ảnh cách nhau 1rem", hang="1rem")
for w in (768, 1280):
    with k.be_rong(w):
        k.hop_huong_dong(".photo-list", f"Ở {w} px ba ảnh nằm một hàng", huong="row")
        k.kiem_gap_s09(".photo-list", f"Ở {w} px hai ảnh cách nhau 1rem", cot="1rem")
k.ket_luan()
