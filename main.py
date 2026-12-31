"""Chương trình menu dòng lệnh ghép sách theo phiếu quà tặng Fahasa. Chạy: python main.py"""
from phieu_qua import make_books, money, check_amount, find_pair, find_many, add_book


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== FAHASA - DÙNG HẾT PHIẾU QUÀ TẶNG =====")
    print("1. Xem sách")
    print("2. Tìm hai cuốn cho một phiếu")
    print("3. Tìm cho nhiều phiếu")
    print("4. Thêm sách")
    print("5. Thoát")


def show_pair(voucher, pair):
    """Có sẵn. In kết quả cho một phiếu."""
    if pair is None:
        print("Phiếu %s: không có hai cuốn nào vừa đúng" % money(voucher))
    else:
        print("Phiếu %s: %s %s + %s %s" % (money(voucher), pair[0][0], pair[0][1], pair[1][0], pair[1][1]))


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    books = make_books()
    codes = {book[0] for book in books}

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            for idx, (code, name, price) in enumerate(books, start=1):
                print(f"{idx}. {code} | {name} | {money(price)}")
            print(f"Có {len(books)} cuốn")

        elif choice == "2":
            raw_voucher = input("Giá trị phiếu: ")
            try:
                voucher = check_amount(raw_voucher)
                pair = find_pair(books, voucher)
                show_pair(voucher, pair)
            except ValueError as error:
                print(f"Lỗi: {error}")

        elif choice == "3":
            raw_list = input("Danh sách phiếu (cách nhau bởi ;): ")
            try:
                results = find_many(books, raw_list)
            except ValueError as error:
                print(f"Lỗi: {error}")
            else:
                for voucher, pair in results:
                    show_pair(voucher, pair)

        elif choice == "4":
            code = input("Mã sách: ")
            name = input("Tên sách: ")
            price_text = input("Giá sách: ")
            try:
                added_book = add_book(books, codes, code, name, price_text)
                print(f"Đã thêm {added_book[0]} | {added_book[1]} | {money(added_book[2])}")
            except ValueError as error:
                print(f"Lỗi: {error}")

        elif choice == "5":
            print(f"Kho có {len(books)} cuốn. Tạm biệt!")
            break

        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
