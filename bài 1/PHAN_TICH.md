# Phân tích và thiết kế: thẻ thành viên Highlands

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem lịch sử và điểm | `choice = "1"` (`str`) | Từng hóa đơn kèm số thứ tự (`1. 45.000đ`...), rồi `Điểm: <p> - Hạng: <hạng>` | Lịch sử rỗng: `Chưa có hóa đơn nào.` |
| 2. Thêm hóa đơn | `choice = "2"`, số tiền (`str` kiểm tra số nguyên `1000..5000000`) | `Đã thêm hóa đơn <tiền>. Điểm mới: <p>.` | Sai số tiền/ngoài khoảng: `Lỗi: Số tiền phải là số nguyên từ 1.000 đến 5.000.000` |
| 3. Đếm hóa đơn lớn | `choice = "3"`, ngưỡng (`str` số nguyên dương) | `Có <k> hóa đơn từ <ngưỡng> trở lên.` | Ngưỡng không nguyên dương: `Lỗi: Ngưỡng phải là số nguyên dương` |
| 4. Hóa đơn lớn nhất | `choice = "4"` (`str`) | `Hóa đơn lớn nhất: <tiền>` | Lịch sử rỗng: `Chưa có hóa đơn nào.` |
| 5. Thoát | `choice = "5"` (`str`) | `Cảm ơn quý khách. Hẹn gặp lại!` và thoát vòng lặp | Lựa chọn menu khác `1..5`: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

## 2. Luồng chương trình

```text
1. Khởi tạo danh sách hóa đơn mẫu bills = make_bills().
2. Lặp vô hạn (while True):
   2.1. Gọi show_menu() hiển thị 5 chức năng.
   2.2. Đọc lựa chọn choice (đã strip khoảng trắng).
   2.3. Nếu choice == "1": gọi show_history(bills) để in lịch sử, tổng điểm và hạng thẻ.
   2.4. Nếu choice == "2":
        - Nhập chuỗi số tiền và gọi add_bill(bills, amount_text) trong khối try...except ValueError.
        - Hợp lệ: tính điểm mới qua total_points(bills) và in "Đã thêm hóa đơn <tiền>. Điểm mới: <p>.".
        - Lỗi: in "Lỗi: Số tiền phải là số nguyên từ 1.000 đến 5.000.000".
   2.5. Nếu choice == "3": gọi count_menu(bills) kiểm tra ngưỡng nguyên dương, đếm bằng count_big() và in kết quả.
   2.6. Nếu choice == "4": gọi largest(bills); nếu None thì in "Chưa có hóa đơn nào.", ngược lại in "Hóa đơn lớn nhất: <tiền>".
   2.7. Nếu choice == "5": in "Cảm ơn quý khách. Hẹn gặp lại!" và break.
   2.8. Trường hợp khác: in "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.".