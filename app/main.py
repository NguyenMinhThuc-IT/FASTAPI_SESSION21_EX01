from Session21.Ex01.app.database import engine, Base
from Session21.Ex01.app.models import User
from Session21.Ex01.app.security import hash_password, verify_password

Base.metadata.create_all(bind=engine)

if __name__ == "__main__":
    password = "Rikkei@123"

    # 1. Băm mật khẩu
    hashed_password = hash_password(password)
    print("Mật khẩu sau khi băm:")
    print(hashed_password)
    print("-" * 50)

    # 2. Kiểm tra mật khẩu đúng
    result_correct = verify_password("Rikkei@123", hashed_password)
    print("Kiểm tra với 'Rikkei@123':", result_correct)

    # 3. Kiểm tra mật khẩu sai
    result_wrong = verify_password("Rikkei@456", hashed_password)
    print("Kiểm tra với 'Rikkei@456':", result_wrong)