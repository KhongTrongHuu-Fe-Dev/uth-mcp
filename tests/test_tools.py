import unittest

from students import tools


class TestTraLichThi(unittest.TestCase):
    def test_co_sinh_vien(self):
        self.assertEqual(len(tools.tra_lich_thi("SV001")), 2)

    def test_khong_phan_biet_hoa_thuong_va_khoang_trang(self):
        self.assertEqual(len(tools.tra_lich_thi("  sv001 ")), 2)

    def test_khong_co_sinh_vien(self):
        self.assertEqual(tools.tra_lich_thi("KHONGTONTAI"), [])


class TestTimQuyChe(unittest.TestCase):
    def test_tim_co_dau(self):
        kq = tools.tim_quy_che("học phí")
        self.assertTrue(any("Học phí" in d for d in kq))

    def test_tim_khong_dau(self):
        kq = tools.tim_quy_che("bao luu")
        self.assertTrue(any("bảo lưu" in d for d in kq))

    def test_tu_khoa_rong(self):
        self.assertEqual(tools.tim_quy_che("   "), [])


if __name__ == "__main__":
    unittest.main()
