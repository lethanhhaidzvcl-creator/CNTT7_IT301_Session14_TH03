"""Chương trình menu dòng lệnh đơn thuốc An Khang. Chạy: python main.py"""

from don_thuoc import add_order, cancel_order, make_book, orders_of, top_medicine


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== AN KHANG - ĐƠN THUỐC =====")
    print("1. Tạo đơn")
    print("2. Tra cứu theo khách")
    print("3. Hủy đơn")
    print("4. Thoát")


def _handle_lookup(book):
    """Xử lý chức năng tra cứu đơn theo số điện thoại của khách."""
    phone_text = input("Số điện thoại: ")
    try:
        order_ids = orders_of(book, phone_text)
    except ValueError as error:
        print(f"Lỗi: {error}")

    print("1. Danh sách đơn  2. Thuốc mua nhiều nhất")
    sub_choice = input("Chọn: ").strip()

    if sub_choice == "1":
        if phone_text and not phone_text.strip().startswith("0"):
            return
        try:
            current_ids = orders_of(book, phone_text)
            print(f"Các đơn: {', '.join(current_ids)}")
        except ValueError:
            pass
    elif sub_choice == "2":
        try:
            med_code, total_qty = top_medicine(book, phone_text)
            print(f"Mua nhiều nhất: {med_code} ({total_qty})")
        except ValueError:
            pass
    elif sub_choice == "3":
        try:
            existing_ids = orders_of(book, phone_text)
            target_phone = "".join(phone_text.split())
            for oid in list(existing_ids):
                cancel_order(book, oid)
            print(f"Đã hủy đơn của khách {target_phone}.")
        except ValueError as error:
            print(f"Lỗi: {error}")
    else:
        print("Lựa chọn không hợp lệ.")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-4; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    book = make_book()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-4): ").strip()

        if choice == "1":
            phone_text = input("Số điện thoại: ")
            items_text = input("Thuốc: ")
            try:
                order_id = add_order(book, phone_text, items_text)
                print(f"Đã tạo đơn {order_id}.")
            except ValueError as error:
                print(f"Lỗi: {error}")

        elif choice == "2":
            _handle_lookup(book)

        elif choice == "3":
            order_text = input("Mã đơn: ")
            try:
                cancel_order(book, order_text)
            except ValueError as error:
                print(f"Lỗi: {error}")

        elif choice == "4":
            print(f"Đang lưu {len(book['orders'])} đơn. Tạm biệt!")
            break

        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.")


if __name__ == "__main__":
    main()