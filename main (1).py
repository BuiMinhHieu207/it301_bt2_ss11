"""Chương trình menu dòng lệnh đọc báo VnExpress. Chạy: python main.py"""
from doc_bao import Reader, visit, go_back, go_forward, history


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== VNEXPRESS - ĐỌC BÁO =====")
    print("1. Xem bài đang đọc")
    print("2. Mở bài")
    print("3. Quay lại")
    print("4. Tiến tới")
    print("5. Xem lịch sử")
    print("6. Thoát")


def show_history(reader):
    """Menu phụ: xem danh sách quay lại được hoặc tiến tới được (không làm đổi dữ liệu)."""
    print("1. Bài quay lại được")
    print("2. Bài tiến tới được")
    sub = input("Chọn (1-2): ").strip()
    if sub == "1":
        items = history(reader, "back")
    elif sub == "2":
        items = history(reader, "forward")
    else:
        print("Lựa chọn không hợp lệ.")
        return
    print(", ".join(items) if items else "(trống)")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-6; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    reader = Reader()                            # trạng thái người đọc, bắt đầu ở A100
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-6): ").strip()
        try:
            if choice == "1":
                print("Đang đọc:", reader.current)
            elif choice == "2":
                code = visit(reader, input("Mã bài: "))
                print("Đang đọc:", code)
            elif choice == "3":
                print("Đang đọc:", go_back(reader))
            elif choice == "4":
                print("Đang đọc:", go_forward(reader))
            elif choice == "5":
                show_history(reader)
            elif choice == "6":
                print("Cảm ơn bạn đã đọc VnExpress!")
                break
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.")
        except ValueError as error:              # lỗi dữ liệu: báo rồi quay lại menu, không dừng chương trình
            print("Lỗi:", error)


if __name__ == "__main__":
    main()
