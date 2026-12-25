"""Chương trình menu dòng lệnh quét vé Lotte Cinema. Chạy: python main.py"""
from quet_ve import make_show, scan, refund, arrived_line, not_arrived


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== LOTTE CINEMA - SOÁT VÉ =====")
    print("1. Quét vé")
    print("2. Hoàn vé")
    print("3. Thống kê suất chiếu")
    print("4. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-4; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    tickets = make_show()
    scanned = set()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-4): ").strip()

        if choice == "1":
            code_text = input("Mã vé: ")
            try:
                seat = scan(tickets, scanned, code_text)
                print(f"Mời vào, ghế {seat}.")
            except ValueError as error:
                print(f"Lỗi: {error}")

        elif choice == "2":
            code_text = input("Mã vé: ")
            try:
                seat = refund(tickets, scanned, code_text)
                print(f"Đã hoàn vé, ghế {seat} được mở bán lại.")
            except ValueError as error:
                print(f"Lỗi: {error}")

        elif choice == "3":
            print("1. Đã vào bao nhiêu khách")
            print("2. Vé chưa vào")
            stat_choice = input("Chọn (1-2): ").strip()
            if stat_choice == "1":
                print(arrived_line(tickets, scanned))
            elif stat_choice == "2":
                items = not_arrived(tickets, scanned)
                if not items:
                    print("Chưa vào: không có.")
                else:
                    print("Chưa vào: " + ", ".join(items))
            else:
                print("Lựa chọn không hợp lệ.")

        elif choice == "4":
            print(f"Đã vào {len(scanned)}/{len(tickets)} khách. Đóng cửa phòng chiếu!")
            break

        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.")


if __name__ == "__main__":
    main()
