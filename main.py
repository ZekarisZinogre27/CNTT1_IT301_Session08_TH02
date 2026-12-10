"""Chương trình menu dòng lệnh danh sách Xem tiếp FPT Play. Chạy: python main.py"""
from xem_tiep import make_list, watch, finish, next_show


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== FPT PLAY - XEM TIẾP =====")
    print("1. Xem danh sách")
    print("2. Mở một chương trình")
    print("3. Xem tiếp")
    print("4. Đánh dấu đã xem xong")
    print("5. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    shows = make_list()
    while True:
        show_menu()
        choice = input("Nhập lựa chọn (1-5): ").strip()
        if choice == "1":
            print("Danh sách xem tiếp:", shows.to_text())
        elif choice == "2":
            title = input("Nhập tên chương trình muốn mở: ")
            removed = watch(shows, title)
            if removed is None:
                print(f"Đã mở {title}.")
            else:
                print(f"Đã mở {title}. Bỏ chương trình cũ nhất: {removed}.")
        elif choice == "3":
            next_title = next_show(shows)
            if next_title is None:
                print("Danh sách rỗng.")
            else:
                print(f"Chương trình tiếp theo: {next_title}.")
        elif choice == "4":
            title = input("Nhập tên chương trình đã xem xong: ")
            try:
                finished = finish(shows, title)
                print(f"Đã đánh dấu {finished} đã xem xong.")
            except ValueError as e:
                print(f"Lỗi: {e}")
        elif choice == "5":
            print("Thoát chương trình.")
            break
        else:
            print("Lựa chọn không hợp lệ. Vui lòng nhập 1-5.")


if __name__ == "__main__":
    main()
