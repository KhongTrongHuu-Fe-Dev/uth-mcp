"""MCP server. Chạy thử:  python server.py

Cần cài:  pip install -r requirements.txt   (thư viện `mcp` chính thức)
Cách nối vào Claude Desktop: xem README.md.

LƯU Ý: file này mình CHƯA chạy thử được (môi trường tạo không có mạng để cài `mcp`).
Nếu gặp lỗi import hoặc cú pháp, dán lỗi cho Claude để sửa cùng.
"""
from mcp.server.fastmcp import FastMCP

from students import tools

mcp = FastMCP("uth-assistant")


@mcp.tool()
def tra_lich_thi(mssv: str) -> list[dict]:
    """Tra lịch thi của sinh viên theo mã số sinh viên (MSSV)."""
    return tools.tra_lich_thi(mssv)


@mcp.tool()
def tim_quy_che(tu_khoa: str) -> list[str]:
    """Tìm các đoạn quy chế đào tạo liên quan đến từ khóa (ví dụ: 'học phí', 'bảo lưu')."""
    return tools.tim_quy_che(tu_khoa)


if __name__ == "__main__":
    mcp.run()
