from passlib.context import CryptContext

# Cấu hình thuật toán Bcrypt
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def hash_password(password: str) -> str:
    """Nhận mật khẩu gốc và trả về chuỗi băm Bcrypt kèm Salt ngẫu nhiên."""
    return pwd_context.hash(password)

def verify_password(plain_password: str, hashed_password: str) -> bool:
    """So sánh mật khẩu người dùng nhập vào với chuỗi băm trong CSDL."""
    return pwd_context.verify(plain_password, hashed_password)