# MVP Task Manager

Ứng dụng quản lý công việc đơn giản xây dựng bằng FastAPI + SQLite.

## Chạy local

```bash
pip install -r requirements.txt
uvicorn app.main:app --reload
```

## API

- `POST /api/v1/register` — Đăng ký tài khoản
- `POST /api/v1/login` — Đăng nhập
- `GET /api/v1/tasks/search?keyword=...` — Tìm kiếm task
- `GET /api/v1/tasks/{id}?current_user_id=...` — Xem task
- `POST /api/v1/tasks` — Tạo task mới
- `GET /api/v1/admin/user-task-report` — Báo cáo tổng hợp
- `GET /health` — Health check

## Tổng hợp 7 lỗi đã cài

| # | Category | Severity | File | Mô tả |
|---|----------|----------|------|-------|
| 1 | Security | High | `auth.py` | MD5 để hash password |
| 2 | Security | Critical | `tasks.py` | SQL Injection qua f-string |
| 3 | Security | High | `tasks.py` | IDOR — không kiểm tra quyền sở hữu task |
| 4 | Performance | Medium | `tasks.py` | N+1 Query trong vòng lặp |
| 5 | Security | Critical | `utils.py` | OS Command Injection qua shell=True |
| 6 | Code Quality | Medium | `utils.py` | Nuốt exception bằng `pass` |
| 7 | Secret | High | `utils.py` | Hardcoded JWT secret key |

> **Lưu ý:** Repo này chứa lỗi **cố tình** nhằm mục đích kiểm thử công cụ review.
> Tuyệt đối **không dùng trên môi trường production**.
