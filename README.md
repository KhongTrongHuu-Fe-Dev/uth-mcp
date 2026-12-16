# UTH MCP Assistant

MCP server cho phép Claude tra lịch thi và quy chế đào tạo. Dự án học tập, dữ liệu hiện tại là mẫu bịa.

## Chạy test (không cần cài gì thêm)

```bash
python -m unittest discover -s tests -t .
```

## Cài và chạy server

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python server.py
```

## Nối vào Claude Desktop

Mở file cấu hình Claude Desktop (Settings > Developer > Edit Config) và thêm:

```json
{
  "mcpServers": {
    "uth-assistant": {
      "command": "/DUONG/DAN/TOI/uth-mcp/.venv/bin/python",
      "args": ["/DUONG/DAN/TOI/uth-mcp/server.py"]
    }
  }
}
```

Thay `/DUONG/DAN/TOI/` bằng đường dẫn thật trên máy bạn (Windows dùng `.venv\Scripts\python.exe`). Khởi động lại Claude Desktop, rồi hỏi: "SV001 thi môn gì?".

Cách cấu hình có thể thay đổi theo phiên bản, nếu khác thì xem docs tại modelcontextprotocol.io.

## Cấu trúc

```
server.py            đăng ký các hàm cho Claude (lớp mỏng)
students/tools.py    các hàm thật, dễ test
core/auth.py         phân quyền (khung trống, làm ở tuần 7-8)
data/                dữ liệu (hiện là mẫu)
tests/               kiểm thử
PLAN.md              kế hoạch 10 tuần
```
