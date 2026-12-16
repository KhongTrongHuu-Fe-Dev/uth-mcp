# Kế hoạch 10 tuần: MCP server cho sinh viên (mở rộng sang cửa hàng sau)

Quy tắc sống còn:
1. Mỗi ngày 60-90 phút, khung giờ cố định (gợi ý 13h-14h30 trước ca 16h).
2. Mỗi ngày 1 commit nhỏ. Ngày mệt chỉ cần 15 phút, không bỏ trắng.
3. Tự gõ lại code, hiểu từng dòng rồi mới commit. Bí quá 30 phút thì hỏi Claude.
4. Cuối tuần viết 5 dòng: học được gì, kẹt ở đâu (thư mục notes/).
5. Không làm sau khi nhậu.

---

## TUẦN 1: Chạy được và hiểu từng phần

- **Ngày 1 (hôm nay):** cài Python 3.11+, Git, VS Code. Giải nén dự án. Tạo repo GitHub, push lên.
- **Ngày 2:** `python -m venv .venv`, kích hoạt, `pip install -r requirements.txt`. Chạy `python -m unittest discover -s tests -t .` phải thấy "OK".
- **Ngày 3:** đọc `students/tools.py`. Tự giải thích hàm `normalize` làm gì (thử `normalize("Học phí")` trong Python).
- **Ngày 4:** tự viết thêm 1 hàm mới trong `tools.py`, ví dụ `tra_lich_hoc(mssv)` với dữ liệu mẫu, kèm 2 test.
- **Ngày 5:** đọc `server.py`. Chạy `python server.py` (nếu lỗi thì dán lỗi cho Claude).
- **Ngày 6-7:** nối vào Claude Desktop (xem README), hỏi "SV001 thi môn gì?" và xem Claude gọi hàm của bạn. Ôn Python: dict, list, function.

**Xong tuần khi:** Claude trả lời được lịch thi từ hàm do chính bạn viết.

## TUẦN 2: Hiểu MCP sâu hơn

- Đọc phần giới thiệu MCP tại modelcontextprotocol.io (dùng Claude dịch nếu khó).
- Thêm 2 hàm mới. Viết docstring thật rõ, vì Claude dựa vào mô tả này để biết khi nào gọi hàm.
- Thử cố ý viết docstring mơ hồ, xem Claude gọi sai thế nào. Ghi lại bài học.
- Xử lý trường hợp lỗi: MSSV sai, từ khóa rỗng.

## TUẦN 3-4: Dữ liệu thật

- Chọn nguồn dữ liệu thật và HỢP PHÁP (quy chế công khai của trường, lịch công khai). Không lấy dữ liệu cá nhân của người khác khi chưa được phép.
- Thay `data/quy_che.md` bằng quy chế thật. Cải thiện tìm kiếm khi thấy kết quả chưa đúng.
- Viết 20 câu hỏi mẫu để kiểm tra, ghi tỉ lệ trả lời đúng.

## TUẦN 5-6: Cho người thật dùng thử

- Đưa 3-5 bạn cùng khoa dùng. Chỉ quan sát họ hỏi gì, ghi lại.
- Sửa theo phản hồi thật. Đưa lên GitHub, viết README rõ ràng.

## TUẦN 7-8: Phân quyền (core)

- Mỗi người dùng một API key. Làm `core/auth.py` thật.
- Mọi hàm kiểm tra: người này có quyền xem dữ liệu này không.
- Thêm ghi log. Viết test cho trường hợp "người A cố xem dữ liệu của người B" (phải bị chặn).

## TUẦN 9-10: Chạy trên mạng + đóng gói

- Đưa server lên mạng (server từ xa) để bạn bè dùng không cần cài.
- Quay video demo 60 giây. Viết README tiếng Anh có sơ đồ kiến trúc.
- Sau đó mới cân nhắc thêm mô-đun `shops/` cho cửa hàng.
