"""Chương trình menu dòng lệnh thẻ thành viên Highlands Coffee. Chạy: python main.py"""
from tich_diem import make_bills, money, total_points, count_big, largest, add_bill, tier


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== HIGHLANDS COFFEE - THẺ THÀNH VIÊN =====")
    print("1. Xem lịch sử và điểm")
    print("2. Thêm hóa đơn")
    print("3. Đếm hóa đơn lớn")
    print("4. Hóa đơn lớn nhất")
    print("5. Thoát")


def _print_bills_recursive(bills, index=0):
    """In từng hóa đơn theo số thứ tự bắt đầu từ 1 bằng đệ quy."""
    if index >= len(bills):
        return
    print(f"{index + 1}. {money(bills[index])}")
    _print_bills_recursive(bills, index + 1)


def show_history(bills):
    """Chức năng 1: mỗi hóa đơn một dòng có số thứ tự, rồi "Điểm: <p> - Hạng: <hạng>"; rỗng in "Chưa có hóa đơn nào."."""
    if not bills:
        print("Chưa có hóa đơn nào.")
        return
    _print_bills_recursive(bills, 0)
    points = total_points(bills)
    member_tier = tier(points)
    print(f"Điểm: {points} - Hạng: {member_tier}")


def count_menu(bills):
    """Chức năng 3: hỏi ngưỡng (số nguyên dương), in "Có <k> hóa đơn từ <ngưỡng> trở lên."."""
    raw_threshold = input("Ngưỡng (đồng): ").strip()
    if not raw_threshold or not raw_threshold.isdigit():
        print("Lỗi: Ngưỡng phải là số nguyên dương")
        return
    threshold = int(raw_threshold)
    if threshold <= 0:
        print("Lỗi: Ngưỡng phải là số nguyên dương")
        return
    matched_count = count_big(bills, threshold)
    print(f"Có {matched_count} hóa đơn từ {threshold} trở lên.")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lựa chọn sai in thông báo và hỏi lại."""
    bills = make_bills()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            show_history(bills)

        elif choice == "2":
            amount_text = input("Số tiền hóa đơn (đồng): ")
            try:
                added_amount = add_bill(bills, amount_text)
                new_points = total_points(bills)
                print(f"Đã thêm hóa đơn {money(added_amount)}. Điểm mới: {new_points}.")
            except ValueError as error:
                print(f"Lỗi: {error}")

        elif choice == "3":
            count_menu(bills)

        elif choice == "4":
            max_bill = largest(bills)
            if max_bill is None:
                print("Chưa có hóa đơn nào.")
            else:
                print(f"Hóa đơn lớn nhất: {money(max_bill)}")

        elif choice == "5":
            print("Cảm ơn quý khách. Hẹn gặp lại!")
            break

        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()