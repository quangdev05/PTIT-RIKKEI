"""Bài thực hành về nhà Session 10 - kiểm dự án "Len Ấm Tay" (index.html, css/style.css, images/).
    python kiem_tra.py                        kiểm starter/index.html và starter/css/style.css
    python kiem_tra.py duong/dan/index.html   kiểm dự án khác
"""
import sys
from pathlib import Path

goc = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(goc / "tools" if (goc / "tools").is_dir() else goc / "cong_cu"))
try:
    from kiem_css import BaiKiemCss, BoGoc, DanhSachPhong, Dem, Vien
except ImportError:
    sys.exit("Không thấy tools/kiem_css.py và kiem_html.py. Giữ nguyên thư mục tools nằm cạnh thư mục bài.")

NEN, CHU, DO, TRANG, VIEN, XANH_REU, NEN_CHAN, CHU_CHAN, VANG = (
    "#fbf7f2", "#2d2424", "#7a2e3b", "#ffffff", "#e6d9cc", "#3f6b4f", "#3b2f2f", "#f3e9dc", "#f2c879")
PHONG_THAN = DanhSachPhong("Inter", "sans-serif")
PHONG_TIEU_DE = DanhSachPhong("Playfair Display", "serif")
KHONG = ("0", "0px")
SAN_PHAM = ["Khăn len đỏ gạch", "Mũ len quả bông", "Găng tay len", "Tất len cổ cao", "Móc khóa len tròn", "Áo gile len"]
k = BaiKiemCss(__file__, "Bài thực hành về nhà Session 10")

k.nhom("Dự án và khung trang")
k.co_tep("css/style.css", "Có thư mục css chứa tệp style.css")
k.co_tep("images/khan-len.png", "Có thư mục images chứa ảnh sản phẩm")
k.ten_tep_du_an()
k.bo_khung(tieu_de="Len Ấm Tay - Đồ len đan tay cho sinh viên")
k.lien_ket_css()
k.google_fonts({"Playfair Display": [700], "Inter": [400, 700]}, "Nhúng Google Fonts: Playfair Display 700; Inter 400, 700; có kết nối trước",
               preconnect=True)
k.thu_tu_link("https://fonts.googleapis.com/css2", "css/style.css", "Thẻ link nhúng phông đứng trước thẻ link nối css/style.css")
k.vung("header", "Phần đầu trang (header) ngay trong body, chứa thanh điều hướng", chua=("nav",))
k.mot_main()
k.vung("footer", "Chân trang (footer) ngay trong body")
k.thu_tu_vung(["header", "main", "footer"], "Các vùng theo thứ tự: header, main, footer")
k.nav_co_lien_ket("Thanh điều hướng có 3 liên kết tới các mục", so_it_nhat=3,
                  cac_lien_ket=[("Sản phẩm", "#san-pham"), ("Cách giặt len", "#giat-len"), ("Liên hệ", "#lien-he")])
k.dan_y([(1, "Đồ len đan tay cho mùa lạnh ở trường"), (2, "Đồ len mới đan")] + [(3, t) for t in SAN_PHAM]
        + [(2, "Len Ấm Tay"), (2, "Cách giặt len"), (2, "Liên hệ")])

k.nhom("Lớp của các thành phần")
k.co_lop("site-header", "Phần đầu trang mang lớp site-header", the="header")
k.co_lop("logo", "Logo là liên kết mang lớp logo", the="a", chua_chu="Len Ấm Tay")
k.co_lop("main-nav", "Thanh điều hướng mang lớp main-nav", the="nav")
k.co_lop("cart-link", "Nút giỏ hàng là liên kết mang lớp cart-link", the="a", chua_chu="Giỏ hàng (1)")
k.lien_ket("Giỏ hàng (1)", "Nút giỏ hàng trỏ tới https://example.com/gio-hang", href="https://example.com/gio-hang")
k.co_lop("product-grid", "Lưới sản phẩm là div mang lớp product-grid", the="div")
k.co_lop("product-card", "Sáu thẻ sản phẩm là article mang lớp product-card", the="article", so=6)
k.co_lop("product-name", "Sáu tên sản phẩm là h3 mang lớp product-name", the="h3", so=6)
k.co_lop("product-price", "Sáu giá là đoạn văn mang lớp product-price", the="p", so=6)
k.co_lop("badge", "Hai nhãn Mới là đoạn văn mang lớp badge", the="p", so=2)
k.co_phan_tu(".product-card .badge", 2, "Hai nhãn Mới nằm trong thẻ sản phẩm")
k.co_lop("site-footer", "Chân trang mang lớp site-footer", the="footer")
k.co_lop("footer-columns", "Hàng cột chân trang là div mang lớp footer-columns", the="div")
k.co_lop("footer-col", "Ba cột chân trang là section mang lớp footer-col", the="section", so=3)
k.danh_sach("ul", ["Giặt tay bằng nước lạnh.", "Không vắt mạnh, phơi nằm ngang.", "Không dùng chất tẩy."], "Cách giặt len là danh sách không thứ tự")
k.co_lop("copyright", "Dòng cuối chân trang mang lớp copyright", the="p")
k.ten_lop_quy_uoc()

k.nhom("Các quy tắc theo bản thiết kế")
k.quy_tac("*", {"box-sizing": "border-box"}, "Quy tắc *: border-box")
k.quy_tac("body", {"margin": KHONG, "font-family": PHONG_THAN, "font-size": "1rem", "line-height": "1.6", "color": CHU, "background-color": NEN},
          "Thân trang: lề 0, Inter 1rem, dòng cao 1.6, chữ chính, nền trang")
k.quy_tac_nhom(["h1", "h2", "h3"], {"font-family": PHONG_TIEU_DE, "color": DO}, "Tiêu đề h1, h2, h3: Playfair Display, đỏ len")
HOP_DAU = {"flex-wrap": "wrap", "justify-content": "space-between", "align-items": "center", "gap": "16px"}
k.quy_tac(".site-header", dict({"display": "flex"}, **HOP_DAU, padding=Dem("16px 20px"), **{"border-bottom": Vien("1px solid #e6d9cc"),
                                                                                            "background-color": TRANG}),
          "Quy tắc .site-header: flex, xuống dòng, space-between, căn giữa dọc, gap 16px, đệm 16px 20px, viền dưới, nền trắng")
k.hop_linh_hoat(".site-header", "Phần đầu trang là hộp linh hoạt có đúng ba con: logo, menu, nút giỏ hàng", mong=HOP_DAU,
                con=("a.logo", "nav.main-nav", "a.cart-link"), so_con=3)
k.quy_tac(".logo", {"font-family": PHONG_TIEU_DE, "font-size": "1.5rem", "font-weight": "700", "text-decoration": "none", "color": DO},
          "Quy tắc .logo: Playfair Display 1.5rem, 700, bỏ gạch chân, đỏ len")
k.quy_tac(".main-nav ul", {"display": "flex", "gap": "20px", "margin": KHONG, "padding": KHONG, "list-style": "none"},
          "Quy tắc .main-nav ul: flex, gap 20px, lề 0, đệm 0, bỏ dấu đầu dòng")
k.hop_linh_hoat(".main-nav ul", "Danh sách menu là hộp linh hoạt chứa 3 mục", mong={"gap": "20px"}, con="li", so_con=3)
k.quy_tac(".main-nav a", {"font-weight": "700", "text-decoration": "none", "color": CHU}, "Quy tắc .main-nav a: 700, bỏ gạch chân, chữ chính")
k.quy_tac(".cart-link", {"padding": Dem("8px 16px"), "border-radius": BoGoc("6px"), "font-weight": "700", "text-decoration": "none",
                         "color": CHU, "background-color": VANG}, "Quy tắc .cart-link: đệm 8px 16px, bo góc 6px, 700, chữ chính, nền vàng len")
k.quy_tac("main", {"padding": Dem("24px 20px")}, "Quy tắc main: đệm 24px 20px")
k.quy_tac(".product-grid", {"display": "flex", "flex-wrap": "wrap", "gap": "20px"}, "Quy tắc .product-grid: flex, xuống dòng, gap 20px")
k.hop_linh_hoat(".product-grid", "Lưới là hộp linh hoạt có đúng 6 con là thẻ sản phẩm", mong={"flex-wrap": "wrap", "gap": "20px"},
                con="article.product-card", so_con=6)
k.phan_tu_co_gian(".product-card", "Sáu thẻ co giãn: hệ số giãn 1, kích thước cơ sở 300px", co_so="300px", so=6)
k.khong_dat_thuoc_tinh(".product-card", ["width", "margin", "margin-right", "margin-left", "margin-top", "margin-bottom"],
                       "Thẻ không có bề rộng cố định, không có lề (khoảng cách là gap của lưới)",
                       "Bề rộng thẻ do kích thước cơ sở và hệ số giãn quyết định; khoảng cách là gap của .product-grid.")
k.quy_tac(".product-card", {"padding": Dem("12px"), "border": Vien("1px solid #e6d9cc"), "border-radius": BoGoc("10px"), "background-color": TRANG},
          "Quy tắc .product-card: đệm 12px, viền 1px liền, bo góc 10px, nền trắng")
k.quy_tac(".product-card img", {"width": "100%", "height": "auto"}, "Quy tắc .product-card img: rộng 100%, cao auto")
k.quy_tac(".badge", {"position": "absolute", "top": "20px", "left": "20px", "margin": KHONG, "padding": Dem("2px 10px"), "border-radius": BoGoc("12px"),
                     "font-size": "0.8125rem", "font-weight": "700", "color": TRANG, "background-color": DO},
          "Quy tắc .badge: định vị tuyệt đối 20px từ mép trên, mép trái; lề 0; đệm 2px 10px; bo góc 12px; 0.8125rem; 700; chữ trắng, nền đỏ len")
k.quy_tac(".product-name", {"margin": Dem("8px 0 4px"), "font-size": "1.125rem"}, "Quy tắc .product-name: lề 8px 0 4px, 1.125rem")
k.quy_tac(".product-price", {"margin": KHONG, "font-weight": "700", "color": XANH_REU}, "Quy tắc .product-price: lề 0, 700, xanh rêu")
k.quy_tac(".site-footer", {"padding": Dem("32px 20px"), "color": CHU_CHAN, "background-color": NEN_CHAN},
          "Quy tắc .site-footer: đệm 32px 20px, chữ kem, nền nâu đậm")
k.quy_tac(".footer-columns", {"display": "flex", "flex-wrap": "wrap", "gap": "24px"}, "Quy tắc .footer-columns: flex, xuống dòng, gap 24px")
k.hop_linh_hoat(".footer-columns", "Hàng cột là hộp linh hoạt có đúng 3 con là cột", mong={"flex-wrap": "wrap", "gap": "24px"},
                con="section.footer-col", so_con=3)
k.phan_tu_co_gian(".footer-col", "Ba cột co giãn: hệ số giãn 1, kích thước cơ sở 200px", co_so="200px", so=3)
k.quy_tac(".footer-col h2", {"margin": Dem("0 0 8px"), "font-size": "1.125rem", "color": TRANG}, "Quy tắc .footer-col h2: lề 0 0 8px, 1.125rem, trắng")
k.quy_tac(".footer-col a", {"color": VANG}, "Quy tắc .footer-col a: vàng len")
k.quy_tac(".copyright", {"margin": Dem("24px 0 0"), "font-size": "0.875rem", "text-align": "center"}, "Quy tắc .copyright: lề 24px 0 0, 0.875rem, căn giữa")

k.nhom("Quy tắc chung")
k.dong_the()
k.long_nhau()
k.khong_dung_s05()
k.khong_css_trong_trang()
k.head_dung_cho()
k.section_co_tieu_de()
k.lien_ket_trong_trang()
k.moi_anh_va_lien_ket()
k.thu_tu_noi_dung(["Len Ấm Tay", "Giỏ hàng (1)", "Đồ len đan tay cho mùa lạnh ở trường", "Nhận đan theo số đo"] + SAN_PHAM[:1] + ["189.000 đồng"]
                  + SAN_PHAM[1:] + ["329.000 đồng", "đan len vào buổi tối", "Giặt tay bằng nước lạnh.", "0905 112 233", "Nhắn tin đặt đan theo số đo",
                                    "lệch đôi chút so với ảnh"], "Nội dung đủ, đúng thứ tự của noi_dung.txt")
k.kiem_tep_css_s10()
k.mau_hex()
k.phong_dung_ma_nhung()
k.phong_co_du_phong()
k.ket_luan()
