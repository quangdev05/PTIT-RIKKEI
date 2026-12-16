"""Bài N1 - kiểm cấu trúc.  Chạy:  python kiem_tra.py   (kiểm starter/index.html)
Kiểm tệp khác:  python kiem_tra.py duong/dan/index.html
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "cong_cu"))
try:
    from kiem_html import BaiKiem
except ImportError:
    sys.exit("Không thấy cong_cu/kiem_html.py. Giữ nguyên thư mục cong_cu nằm cạnh thư mục bài tập.")

k = BaiKiem(__file__, "N1")
k.bo_khung(tieu_de="Đăng ký ở ký túc xá học kỳ hè")
k.dong_the()
k.long_nhau()
k.khong_dung_s03()
k.bieu_mau("Biểu mẫu gửi tới /phong-he bằng post", action="/phong-he", method="post")
k.o_trong_bieu_mau()
k.o_nhap("ho_ten", "Họ tên còn nguyên: bắt buộc nhập", kieu="text", nhan="Họ tên", bat_buoc=True)
k.o_nhap("ma_sinh_vien", "Mã sinh viên còn nguyên: bắt buộc nhập", kieu="text", nhan="Mã sinh viên", bat_buoc=True)
k.nhom_chon("loai_phong", "Loại phòng: chọn đúng một trong hai, bắt buộc chọn", kieu="radio",
            cac_gia_tri=["phong_4", "phong_6"], cac_nhan=["Phòng 4 người", "Phòng 6 người"], bat_buoc=True)
k.danh_sach_chon("khu_nha", "Khu nhà: chọn trong danh sách ba nhà, gửi đúng value",
                 [("nha_a", "Nhà A"), ("nha_b", "Nhà B"), ("nha_c", "Nhà C")], nhan="Khu nhà")
k.nhom_chon("tien_ich", "Tiện ích: chọn được nhiều, cùng tên trường tien_ich", kieu="checkbox",
            cac_gia_tri=["may_giat", "tu_lanh", "de_xe"], cac_nhan=["Máy giặt chung", "Tủ lạnh chung", "Chỗ để xe đạp"])
k.o_nhap("ghi_chu", "Ghi chú: nhiều dòng, tối đa 150 ký tự", kieu="textarea", nhan="Ghi chú", maxlength="150")
k.moi_o_co_nhan()
k.moi_o_co_name()
k.quy_uoc_id_name()
k.nut("submit", "Gửi phiếu", "Nút \"Gửi phiếu\" gửi biểu mẫu")
k.nut("reset", "Nhập lại", "Nút \"Nhập lại\" đưa các ô về ban đầu, không gửi")
k.ket_luan()
