"""Phân quyền (core). HIỆN LÀ KHUNG TRỐNG. Làm thật ở tuần 7-10.

Ý tưởng sẽ làm:
  - mỗi người dùng có một API key
  - xac_thuc(api_key) -> trả về người dùng (hoặc báo lỗi)
  - mọi hàm dữ liệu gọi xac_thuc trước, rồi kiểm tra người đó có quyền xem dữ liệu này không
"""


class LoiKhongCoQuyen(Exception):
    pass


def xac_thuc(api_key: str) -> dict:
    raise NotImplementedError("Làm ở tuần 7-10")
