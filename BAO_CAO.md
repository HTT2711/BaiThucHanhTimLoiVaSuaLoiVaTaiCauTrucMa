# Báo cáo nhóm <07>: tìm lỗi, sửa lỗi và tái cấu trúc

Thành viên và vai trò: <Lê Đức Thương, Hồ Thị Thảo Vy (Người kiểm thử)>, <Huỳnh Thế Tần (Người rà soát)>, <Trương Việt Huy (Người lập trình)>, <Phan Thị Thu Ngân (Người ghi chép)>

## 1. Nhật ký lỗi

| ID | Hàm | Triệu chứng và cách tái hiện | Nguyên nhân gốc | Loại | Mức độ | Phát hiện bằng | Trạng thái | Commit sửa |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| D1 | calc_total | Số tiền sau giảm đúng 500 vẫn bị phí vận chuyển 30: ghế giá 500 trả 580.0 thay vì 550.0 (R4) | Điều kiện `t > 500` thiếu giá trị biên | Giá trị biên | Cao | Test nền | Đã sửa | f1c8e01 |
| D2 | cancel_order | Hủy được đơn shipped và đơn cancelled (trả True, đổi trạng thái); R6 chỉ cho new/paid | `!= "delivered"` không tương đương danh sách trạng thái được phép | Luật nghiệp vụ | Cao | Test nền | Đã sửa | ec65050 |
| D3 | paginate | `paginate(list(range(10)), 1, 3)` trả [3,4,5] thay vì [0,1,2]; trang cuối bị mất (R8) | `start = page * size` lệch chỉ số vì trang tính từ 1 | Lệch chỉ số | Trung bình | Test nền | Đã sửa | 875ad9b |
| D4 | Order.__init__ | `a=Order(1,"Ann"); b=Order(2,"Bob"); add_item(a,"Bút",10)` thì `b.items` cũng có hàng (R11) | Tham số mặc định `items=[]` là một list dùng chung | Trạng thái dùng chung | Cao | Rà soát mã (checklist) | Đã sửa | 48b335f |
| D5 | calc_total | Bút giá 30 + mã FIXED50 trả 8.0 thay vì 30.0 (R2) | `t - 50` không chặn ở 0 nên số tiền âm | Phép trừ / biên | Cao | Phân tích giá trị biên | Đã sửa | 19ec2c1 |
| D6 | calc_total | Mã lạ `"KHONGCO"` ném KeyError thay vì không giảm (R2) | `RATES[o.coupon]` truy cập mã không có trong bảng | Đầu vào không hợp lệ | Cao | Thử nghiệm khám phá | Đã sửa | 3da9e0f |
| D7 | calc_total | 3 Cáp giá 19.99 trả 95.967 thay vì 95.97 (R5, ví dụ mục 3) | Không làm tròn 2 chữ số ở bước cuối | Số học | Cao | Test từ đặc tả | Đã sửa | 4aa5e3e |
| D8 | find_orders_by_customer | Tìm "Ann" trả cả khách "Annabel" (R7) | Dùng `in` (chứa) thay vì `==` | Luật nghiệp vụ | Trung bình | Rà soát mã (checklist) | Đã sửa | e2e4aa3 |
| D9 | average_order_value | `average_order_value([])` ném ZeroDivisionError thay vì trả 0 (R9) | Chia cho `len(orders)` không kiểm tra rỗng | Chia cho 0 | Trung bình | Rà soát mã (checklist) | Đã sửa | 3493eca |
| D10 | load_orders | Tệp mở bằng `open()` không được đóng (R12); test dùng spy trên `open` thấy `closed == False` | `json.load(open(path))` không có `with` hoặc `close()` | Tài nguyên | Thấp | Rà soát mã (checklist) | Đã sửa | 12f4853 |

## 2. Nhật ký tái cấu trúc

| STT | Phép | Nơi áp dụng | Trước | Sau | Commit |
| --- | --- | --- | --- | --- | --- |
| 1 | Xóa mã chết | Đầu tệp, calc_total | `import os`, `import datetime` không dùng; chú thích `# old_total` | Đã xóa, pyflakes 2 → 0 | 868c475 |
| 2 | Hằng số có tên | calc_total, average_order_value, total_revenue | 50, 500, 30, 0.1, 2 viết thẳng | FIXED_DISCOUNT_AMOUNT, FREE_SHIPPING_THRESHOLD, SHIPPING_FEE, TAX_RATE, MONEY_DIGITS | d1e0667 |
| 3 | Đổi tên | Mọi hàm | `t, i, s, x, o, lst, r, d, f` | `amount, item, shipping, tax, order, orders, matches, record, file` | 76050ad |
| 4 | Tách hàm | calc_total | Một hàm 18 dòng làm 3 việc | `subtotal`, `apply_discount`, `shipping_fee`; calc_total còn 5 dòng | b0b25cc, 44ba407, 9956e01 |
| 5 | Loại bỏ trùng lặp | subtotal và invoice_text; average và revenue | `price * qty` viết hai nơi; hai vòng cộng tổng giống nhau | `line_total`; `sum_totals` | 44e6efb, 0553eae |
| 6 | Bảng dữ liệu | apply_discount | Nhánh `== "FIXED50"` riêng lẻ | `FIXED_DISCOUNTS = {"FIXED50": 50}` cùng kiểu với `RATES` | 22ab4b1 |
| 7 | List comprehension | find_orders_by_customer, load_orders | Vòng `for` + `append` | Biểu thức một dòng | 6c58e9f |
| 8 | f-string | invoice_text | Nối chuỗi bằng `+` và `str()` | f-string, đầu ra không đổi (characterization test, commit 22452b3) | 2485a79 |

## 3. Số liệu trước và sau

| Chỉ số | Trước | Sau |
| --- | --- | --- |
| Số test (xanh / tổng) | 7 / 10 (mã xuất phát) | 37 / 37 |
| Số lỗi tìm được / đã sửa | 0 / 0 | 10 / 10 |
| Số test mới viết | 0 | 27 (gồm 2 characterization test) |
| Số dòng của orders.py | 99 (*) | 108 |
| Số dòng của calc_total | 18 (*) | 5 |
| Số cảnh báo pyflakes | 2 (*) | 0 |
| Số hằng số ma thuật trong calc_total | 5 (*) | 0 |
| Số tên biến một chữ cái (đếm theo từng hàm) | 16 (*) | 0 |

(*) Đo ở phút 80, sau khi sửa lỗi và trước khi tái cấu trúc. Mã xuất phát có 96 dòng. Số dòng orders.py tăng vì tách hàm thêm dòng `def` và dòng trống; mục tiêu là hàm ngắn, dễ đọc chứ không phải ít dòng.

## 4. Câu hỏi làm rõ

1. Làm tròn nửa xu (R5, R9): `round` của Python làm tròn theo giá trị nhị phân nên 2053.435 có thể ra 2053.43 hoặc 2053.44. Đề nghị chọn một quy tắc (ví dụ dùng `Decimal` và làm tròn nửa lên).
2. `price` hoặc `qty` âm, hoặc `qty = 0` (R1): chấp nhận hay báo lỗi? Hiện mã tính theo công thức.
3. Mã giảm giá viết thường (`"save10"`) hoặc có khoảng trắng (R2): hiện bị coi là mã không hợp lệ nên không giảm. Có cần chuẩn hóa không?
4. Tên khách có khoảng trắng thừa ở đầu hoặc cuối (R7): "so khớp chính xác" có gồm việc cắt khoảng trắng không?
5. `load_orders` khi thiếu `id` hoặc `customer` (R12 chỉ nói về `items` và `coupon`): hiện ném KeyError, đề nghị đặc tả rõ.

## 5. Phản tư

1. Rà soát mã theo checklist tìm được nhiều lỗi nhất (D4, D8, D9, D10). D4 và D10 gần như không có triệu chứng nếu chỉ chạy test: D4 chỉ lộ khi tạo hai đơn liên tiếp, D10 cần theo dõi chính lời gọi `open`. Hai lỗi này chỉ thấy khi đọc mã.
2. Có. Lúc đầu 7 test xanh nhưng mã còn 7 lỗi (D4 đến D10) mà test nền không chạm tới. Ví dụ `test_find_customer_exact_name` xanh dù D8 còn đó, `test_average_of_two_orders` xanh dù D9 còn đó. Test nền chỉ kiểm tra đường đi thuận, nên test xanh chưa chứng minh mã đúng.
3. Các bản sửa lỗi không gây hồi quy. Bản tái cấu trúc đầu tiên của average_order_value và total_revenue dùng `sum()`: từ Python 3.12 `sum()` cộng bù sai số số thực nên kết quả lệch 0.01 ở 29/3000 ca nằm sát nửa xu (ví dụ 2053.44 thành 2053.43), trong khi cả 37 test vẫn xanh. Lỗi này được phát hiện nhờ so sánh bản trước và sau tái cấu trúc trên 40.000 đầu vào ngẫu nhiên; nhóm đã hoàn tác và giữ vòng `for` trong `sum_totals`.
4. Tách hàm hiệu quả nhất: calc_total từ 18 xuống 5 dòng, hằng số ma thuật từ 5 xuống 0. Characterization test cho phép đổi tên biến, dùng `line_total` và f-string trong `invoice_text` (hàm chưa có test nào) mà vẫn biết đầu ra không đổi.
5. Nhóm sẽ thêm test thuộc tính hoặc so sánh ngẫu nhiên vào bộ test thường trực (để bắt lỗi kiểu `sum()`), thêm test nửa xu sau khi có câu trả lời cho câu hỏi làm rõ số 1, và đo độ phủ mã bằng coverage.

## Phụ lục: kết quả lần chạy cuối

### python -m pytest -v

```text
```

### git log --oneline

```text
2485a79 refactor: viết lại invoice_text bằng f-string
0553eae refactor: loại bỏ trùng lặp vòng cộng tổng thanh toán bằng hàm sum_totals
6c58e9f refactor: dùng list comprehension trong find_orders_by_customer và load_orders
22ab4b1 refactor: thay nhánh so sánh mã FIXED50 bằng bảng ánh xạ FIXED_DISCOUNTS
44e6efb refactor: loại bỏ trùng lặp phép nhân price x qty bằng hàm line_total
9956e01 refactor: tách hàm shipping_fee khỏi calc_total
44ba407 refactor: tách hàm apply_discount khỏi calc_total
b0b25cc refactor: tách hàm subtotal khỏi calc_total
76050ad refactor: đổi tên biến và tham số một chữ cái thành tên nói rõ vai trò
d1e0667 refactor: thay số ma thuật (50, 500, 30, 0.1, 2) bằng hằng số có tên
868c475 refactor: xóa mã chết (import os, import datetime không dùng và dòng chú thích old_total)
22452b3 test: characterization test cho invoice_text trước khi đụng vào invoice_text
12f4853 fix(D10): đóng tệp sau khi đọc bằng with
3493eca fix(D9): danh sách rỗng trả 0 thay vì chia cho 0
e2e4aa3 fix(D8): so khớp chính xác toàn bộ tên khách thay vì chuỗi con
875ad9b fix(D3): số trang bắt đầu từ 1 nên vị trí đầu là (page - 1) * size
4aa5e3e fix(D7): làm tròn tổng thanh toán 2 chữ số ở bước cuối
3da9e0f fix(D6): mã giảm giá không hợp lệ thì không giảm, không ném KeyError
19ec2c1 fix(D5): mã FIXED50 không làm số tiền sau giảm nhỏ hơn 0
48b335f fix(D4): mỗi đơn có danh sách mặt hàng riêng (bỏ tham số mặc định kiểu list)
ec65050 fix(D2): chỉ hủy được đơn ở trạng thái new hoặc paid
f1c8e01 fix(D1): miễn phí vận chuyển khi số tiền sau giảm đạt đúng 500
fd22a63 test: kiểm tra total_revenue bỏ qua đơn cancelled (R10, hàm đúng, làm lưới an toàn)
b037ce3 test(D10): kiểm tra load_orders đóng tệp sau khi đọc
87ac7d7 test(D9): kiểm tra giá trị đơn trung bình của danh sách rỗng
5306ca5 test(D8): kiểm tra tìm khách hàng theo tên chính xác
17e723b test(D7): kiểm tra làm tròn 2 chữ số ở bước cuối
1784aca test(D6): kiểm tra mã giảm giá không hợp lệ thì không giảm
b60e565 test(D5): kiểm tra mã FIXED50 không làm số tiền xuống dưới 0
1bd5302 test(D4): kiểm tra hai đơn không dùng chung danh sách mặt hàng
f190c1b test(D3): kiểm tra phân trang bắt đầu từ trang 1
acdc4fa test(D2): kiểm tra chỉ hủy được đơn new hoặc paid
19af912 test(D1): kiểm tra miễn phí vận chuyển khi số tiền sau giảm đúng 500
1c1cdb7 test: khung file test_found_defects.py
2a33a46 chore: mã xuất phát
```
