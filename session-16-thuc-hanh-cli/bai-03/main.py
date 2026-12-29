"""Chương trình menu dòng lệnh lịch suất chiếu Galaxy Cinema. Chạy: python main.py"""
from suat_chieu import make_shows, add_show, sort_shows, book


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== GALAXY CINEMA - LỊCH SUẤT CHIẾU =====")
    print("1. Xem suất chiếu")
    print("2. Thêm suất chiếu")
    print("3. Đặt vé")
    print("4. Thoát")


def main():
    """Vòng lặp menu; chức năng 1 có menu phụ (1. Theo giờ chiếu, 2. Theo ghế trống); lỗi in "Lỗi: <thông báo>"."""
    shows = make_shows()
    while True:
        show_menu()
        main_choice = input("Chọn chức năng (1-4): ").strip()
        if main_choice == "1":
            print()
            print("1. Theo giờ chiếu")
            print("2. Theo ghế trống")
            sub_choice = input("Chọn cách xem (1-2): ").strip()
            if sub_choice != "1" and sub_choice != "2":
                print("Lựa chọn không hợp lệ, vui lòng nhập 1 hoặc 2.")
            else:
                if sub_choice == "1":
                    rows, pass_count = sort_shows(shows, "gio")
                else:
                    rows, pass_count = sort_shows(shows, "ghe")
                for show in rows:
                    if show[3] == 0:
                        print(show[0] + " | " + show[2] + " | " + show[1] + " | Hết vé")
                    else:
                        print(show[0] + " | " + show[2] + " | " + show[1] + " | " + str(show[3]) + " ghế trống")
                print("(xếp xong sau " + str(pass_count) + " lượt)")
        elif main_choice == "2":
            code_text = input("Nhập mã suất: ").strip()
            film_text = input("Nhập tên phim: ").strip()
            time_text = input("Nhập giờ chiếu: ").strip()
            seats_text = input("Nhập số ghế trống: ").strip()
            try:
                code_added = add_show(shows, code_text, film_text, time_text, seats_text)
                print("Đã thêm suất " + code_added)
            except ValueError as error:
                print("Lỗi: " + str(error))
        elif main_choice == "3":
            code_text = input("Nhập mã suất: ").strip()
            qty_text = input("Nhập số vé: ").strip()
            try:
                seats_left = book(shows, code_text, qty_text)
                print("Đặt vé thành công. Còn " + str(seats_left) + " ghế")
            except ValueError as error:
                print("Lỗi: " + str(error))
        elif main_choice == "4":
            print("Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.")


if __name__ == "__main__":
    main()
