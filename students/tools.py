"""Các hàm thuần Python cho sinh viên. KHÔNG phụ thuộc thư viện MCP.

Cố ý tách riêng: hàm thường thì test dễ, hiểu dễ. server.py chỉ là
lớp mỏng "đăng ký" các hàm này cho Claude thấy.
"""
import unicodedata
from pathlib import Path

DATA_DIR = Path(__file__).resolve().parent.parent / "data"

# DỮ LIỆU MẪU BỊA. Tuần 3 bạn thay bằng nguồn thật (xin phép trước).
LICH_THI = {
    "SV001": [
        {"mon": "Cơ sở dữ liệu", "ngay": "2027-01-05", "gio": "07:30", "phong": "A101"},
        {"mon": "Lập trình web", "ngay": "2027-01-08", "gio": "13:00", "phong": "B203"},
    ],
    "SV002": [
        {"mon": "Mạng máy tính", "ngay": "2027-01-06", "gio": "09:30", "phong": "A205"},
    ],
}


def normalize(text: str) -> str:
    """Bỏ dấu, hạ chữ thường: 'Học phí' -> 'hoc phi'. Người dùng hay gõ không dấu."""
    text = text.lower().replace("đ", "d")
    text = unicodedata.normalize("NFD", text)
    return "".join(c for c in text if unicodedata.category(c) != "Mn")


def tra_lich_thi(mssv: str) -> list[dict]:
    """Trả về danh sách lịch thi của một sinh viên. Rỗng nếu không tìm thấy."""
    return LICH_THI.get(mssv.strip().upper(), [])


def tim_quy_che(tu_khoa: str, toi_da: int = 3) -> list[str]:
    """Tìm các đoạn trong data/quy_che.md chứa từ khóa. Trả về tối đa `toi_da` đoạn."""
    path = DATA_DIR / "quy_che.md"
    if not path.exists():
        return []
    tokens = normalize(tu_khoa).split()
    if not tokens:
        return []
    ket_qua = []
    for doan in path.read_text(encoding="utf-8").split("\n\n"):
        doan = doan.strip()
        if not doan:
            continue
        diem = sum(1 for t in tokens if t in normalize(doan))
        if diem > 0:
            ket_qua.append((diem, doan))
    ket_qua.sort(key=lambda x: x[0], reverse=True)
    return [d for _, d in ket_qua[:toi_da]]
