"""Bài C2 - kiểm cấu trúc.  Chạy:  python kiem_tra.py   (kiểm starter/index.html và starter/css/style.css)
Kiểm thư mục khác:  python kiem_tra.py duong/dan/index.html
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "cong_cu"))
try:
    from kiem_css import BaiKiemCss, DanhSachPhong
except ImportError:
    sys.exit("Không thấy cong_cu/kiem_css.py và cong_cu/kiem_html.py. Giữ nguyên thư mục cong_cu nằm cạnh thư mục bài tập.")

k = BaiKiemCss(__file__, "C2")
k.bo_khung(tieu_de="Thông báo tạm ngừng cấp nước")
k.dong_the()
k.long_nhau()
k.khong_dung_s05()
k.chu_nguyen_van(["Thông báo tạm ngừng cấp nước"], "h1", "Tiêu đề trang giữ nguyên chữ như đã viết")
k.nhom("Nối tệp CSS ngoài")
k.co_tep_css()
k.lien_ket_css()
k.khong_css_trong_trang()
k.nhom("Tệp css/style.css")
k.kiem_tep_css()
k.quy_tac("body", {"font-family": DanhSachPhong("Arial", "sans-serif", can_co_san=False), "font-size": "16px",
                   "line-height": "1.6", "color": "#2e2e2e", "background-color": "#fdfaf3"},
          "Thân trang: Arial, họ chung sans-serif; 16px; dòng cao 1.6 lần; chữ #2e2e2e; nền #fdfaf3")
k.quy_tac("h1", {"font-size": "28px", "color": "#0e5a6d", "text-transform": "uppercase"},
          "Tiêu đề trang: 28px; màu #0e5a6d; hiện chữ in hoa")
k.quy_tac("strong", {"color": "#a3271c"}, "Khung giờ ngừng cấp nước (strong) màu #a3271c")
k.quy_tac("blockquote", {"font-style": "italic", "background-color": "rgba(14, 90, 109, 0.1)"},
          "Lời nhắn (blockquote): chữ nghiêng; nền #0e5a6d với độ trong suốt 0.1")
k.quy_tac("footer", {"font-size": "14px", "color": "#5b5b5b", "text-align": "center"},
          "Chân trang: 14px; màu #5b5b5b; căn giữa")
k.ket_luan()
