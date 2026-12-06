# Báo cáo nhóm <07>: tìm lỗi, sửa lỗi và tái cấu trúc

Thành viên và vai trò: <Lê Đức Thương, Hồ Thị Thảo Vy (Người kiểm thử)>, <Huỳnh Thế Tần (Người rà soát)>, <Trương Việt Huy (Người lập trình)>, <Phan Thị Thu Ngân (Người ghi chép)>

## 1. Nhật ký lỗi

| ID | Hàm | Triệu chứng và cách tái hiện | Nguyên nhân gốc | Loại | Mức độ | Phát hiện bằng | Trạng thái | Commit sửa |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| D1 | calc_total | Số tiền sau giảm đúng 500 vẫn bị phí vận chuyển 30: ghế giá 500 trả 580.0 thay vì 550.0 (R4) | Điều kiện `t > 500` thiếu giá trị biên | Giá trị biên | Cao | Test nền | Đã sửa | b171aaa |
| D2 | cancel_order | Hủy được đơn shipped và đơn cancelled (trả True, đổi trạng thái); R6 chỉ cho new/paid | `!= "delivered"` không tương đương danh sách trạng thái được phép | Luật nghiệp vụ | Cao | Test nền | Đã sửa | 8b18bed |
| D3 | paginate | `paginate(list(range(10)), 1, 3)` trả [3,4,5] thay vì [0,1,2]; trang cuối bị mất (R8) | `start = page * size` lệch chỉ số vì trang tính từ 1 | Lệch chỉ số | Trung bình | Test nền | Đã sửa | 2cad127 |
| D4 | Order.__init__ | `a=Order(1,"Ann"); b=Order(2,"Bob"); add_item(a,"Bút",10)` thì `b.items` cũng có hàng (R11) | Tham số mặc định `items=[]` là một list dùng chung | Trạng thái dùng chung | Cao | Rà soát mã (checklist) | Đã sửa | efb7266 |
| D5 | calc_total | Bút giá 30 + mã FIXED50 trả 8.0 thay vì 30.0 (R2) | `t - 50` không chặn ở 0 nên số tiền âm | Phép trừ / biên | Cao | Phân tích giá trị biên | Đã sửa | 02ac64b |
| D6 | calc_total | Mã lạ `"INVALID"` ném KeyError thay vì không giảm (R2) | `RATES[o.coupon]` truy cập mã không có trong bảng | Đầu vào không hợp lệ | Cao | Thử nghiệm khám phá | Đã sửa | 4d43e25 |
| D7 | calc_total | 3 Cáp giá 19.99 trả 95.967 thay vì 95.97 (R5, ví dụ mục 3) | Không làm tròn 2 chữ số ở bước cuối | Số học | Cao | Test từ đặc tả | Đã sửa | 3f23ddf |
| D8 | find_orders_by_customer | Tìm "Ann" trả cả khách "Anna" (R7) | Dùng `in` (chứa) thay vì `==` | Luật nghiệp vụ | Trung bình | Rà soát mã (checklist) | Đã sửa | fc90404 |
| D9 | average_order_value | `average_order_value([])` ném ZeroDivisionError thay vì trả 0 (R9) | Chia cho `len(orders)` không kiểm tra rỗng | Chia cho 0 | Trung bình | Rà soát mã (checklist) | Đã sửa | 9412c3d |
| D10 | load_orders | Tệp mở bằng `open()` không được đóng (R12); test dùng spy trên `open` thấy `closed == False` | `json.load(open(path))` không có `with` hoặc `close()` | Tài nguyên | Thấp | Rà soát mã (checklist) | Đã sửa | a8931cb |

## 2. Nhật ký tái cấu trúc

| STT | Phép | Nơi áp dụng | Trước | Sau | Commit |
| --- | --- | --- | --- | --- | --- |
| 1 | Xóa mã chết | Đầu tệp, calc_total | `import os`, `import datetime` không dùng; chú thích `# old_total` | Đã xóa, pyflakes 2 → 0 | 5749014 |
| 2 | Hằng số có tên | Đầu tệp, calc_total | 50, 500, 30, 0, 0.1 viết thẳng | `FIXED_DISCOUNT`, `FREE_SHIP_THRESHOLD`, `SHIPPING_FEE`, `FREE_SHIPPING_FEE`, `TAX_RATE` | 6effb32 |
| 3 | Đổi tên | Mọi hàm | `o, t, i, s, x, lst, r, d, f` | `order, subtotal, item, shipping, tax, orders, matched, entry, file` | 7161b9d |
| 4 | Tách hàm | calc_total | Một hàm 18 dòng làm nhiều việc | Tách `calc_subtotal` và `apply_discount`; `calc_total` còn 5 dòng | fdc10df |
| 5 | Dùng sum, list comprehension và f-string | find_orders_by_customer, average_order_value, total_revenue, load_orders, invoice_text | Vòng `for` cộng dồn/append và nối chuỗi `+ str()` | `sum(...)`, list comprehension và f-string (bảo vệ bởi characterization test `95900e9`) | 37c9590 |

## 3. Số liệu trước và sau

| Chỉ số | Trước | Sau |
| --- | --- | --- |
| Số test (xanh / tổng) | 7 / 10 (mã xuất phát) | 24 / 24 |
| Số lỗi tìm được / đã sửa | 0 / 0 | 10 / 10 |
| Số test mới viết | 0 | 14 (gồm 1 characterization test) |
| Số dòng của orders.py | 100 (*) | 96 |
| Số dòng của calc_total | 18 (*) | 5 |
| Số cảnh báo pyflakes | 2 (*) | 0 |
| Số hằng số ma thuật trong calc_total | 5 (*) | 0 |
| Số tên biến một chữ cái (đếm theo từng hàm) | 16 (*) | 0 |

(*) Đo ở phút 80, sau khi sửa đủ 10 lỗi và trước khi tái cấu trúc. Mã xuất phát có 96 dòng.

## 4. Câu hỏi làm rõ

1. Làm tròn nửa xu (R5, R9): `round` của Python làm tròn theo giá trị nhị phân nên 2053.435 có thể ra 2053.43 hoặc 2053.44. Đề nghị chọn một quy tắc (ví dụ dùng `Decimal` và làm tròn nửa lên).
2. `price` hoặc `qty` âm, hoặc `qty = 0` (R1): chấp nhận hay báo lỗi? Hiện mã tính theo công thức.
3. Mã giảm giá viết thường (`"save10"`) hoặc có khoảng trắng (R2): hiện bị coi là mã không hợp lệ nên không giảm. Có cần chuẩn hóa không?
4. Tên khách có khoảng trắng thừa ở đầu hoặc cuối (R7): "so khớp chính xác" có gồm việc cắt khoảng trắng không?
5. `load_orders` khi thiếu `id` hoặc `customer` (R12 chỉ nói về `items` và `coupon`): hiện ném KeyError, đề nghị đặc tả rõ.

## 5. Phản tư

1. Rà soát mã theo checklist tìm được nhiều lỗi nhất (D4, D8, D9, D10). D4 và D10 gần như không có triệu chứng nếu chỉ chạy test: D4 chỉ lộ khi tạo hai đơn liên tiếp, D10 cần theo dõi chính lời gọi `open`. Hai lỗi này chỉ thấy khi đọc mã.
2. Có. Lúc đầu 7 test xanh nhưng mã còn 7 lỗi (D4 đến D10) mà test nền không chạm tới. Ví dụ `test_find_customer_exact_name` xanh dù D8 còn đó, `test_average_of_two_orders` xanh dù D9 còn đó. Test nền chỉ kiểm tra đường đi thuận, nên test xanh chưa chứng minh mã đúng.
3. Khi gộp code giữa các thành viên và sửa lại các hàm tính toán trong `calc_total`, việc chạy lại toàn bộ bộ test sau mỗi sửa đổi giúp phát hiện ngay các lỗi thiếu hoặc hồi quy (như lỗi D2 ở `cancel_order` bị sót sau khi gộp nhánh).
4. Tách hàm hiệu quả nhất: `calc_total` từ 18 xuống 5 dòng, hằng số ma thuật từ 5 xuống 0. Characterization test cho phép đổi tên biến và chuyển sang f-string trong `invoice_text` (hàm chưa có test nào) mà vẫn đảm bảo đầu ra không đổi.
5. Nhóm sẽ thêm test kiểm tra các ca biên của `total_revenue`, xử lý tệp JSON thiếu trường bắt buộc (`id`, `customer`) trong `load_orders`, và đo độ phủ mã bằng coverage.

## Phụ lục: kết quả lần chạy cuối

### python -m pytest -v

```text
============================= test session starts =============================
platform win32 -- Python 3.11.9, pytest-9.2.0, pluggy-1.7.0 -- C:\Users\subin\AppData\Local\Programs\Python\Python311\python.exe
cachedir: .pytest_cache
rootdir: D:\student-kit\student-kit
collecting ... collected 24 items

test_found_defects.py::test_paginate_boundaries PASSED                   [  4%]
test_found_defects.py::test_calc_total_invalid_coupon PASSED             [  8%]
test_found_defects.py::test_paginate_second_page PASSED                  [ 12%]
test_found_defects.py::test_average_empty_orders PASSED                  [ 16%]
test_found_defects.py::test_order_default_items_not_shared PASSED        [ 20%]
test_found_defects.py::test_load_orders_closes_file PASSED               [ 25%]
test_found_defects.py::test_d1_free_shipping_exact_500 PASSED            [ 29%]
test_found_defects.py::test_d1_shipping_below_500 PASSED                 [ 33%]
test_found_defects.py::test_d2_cancel_paid_order_succeeds PASSED         [ 37%]
test_found_defects.py::test_d2_cancel_delivered_order_rejected PASSED    [ 41%]
test_found_defects.py::test_calc_total_fixed50_not_negative PASSED       [ 45%]
test_found_defects.py::test_find_customer_exact_match_only PASSED        [ 50%]
test_found_defects.py::test_calc_total_rounding_two_decimals PASSED      [ 54%]
test_found_defects.py::test_invoice_text_characterization PASSED         [ 58%]
test_orders.py::test_total_no_coupon PASSED                              [ 62%]
test_orders.py::test_total_with_save10 PASSED                            [ 66%]
test_orders.py::test_free_shipping_above_threshold PASSED                [ 70%]
test_orders.py::test_free_shipping_at_threshold PASSED                   [ 75%]
test_orders.py::test_cancel_new_order PASSED                             [ 79%]
test_orders.py::test_cancel_shipped_order_is_rejected PASSED             [ 83%]
test_orders.py::test_find_customer_exact_name PASSED                     [ 87%]
test_orders.py::test_paginate_first_page PASSED                          [ 91%]
test_orders.py::test_paginate_rejects_page_zero PASSED                   [ 95%]
test_orders.py::test_average_of_two_orders PASSED                        [100%]

============================= 24 passed in 0.05s ==============================
```

### git log --oneline

```text
37c9590 refactor: dùng sum, list comprehension và f-string
fdc10df refactor: tách hàm calc_subtotal và apply_discount khỏi calc_total
7161b9d refactor: đổi tên biến một chữ cái sang tên rõ nghĩa
6effb32 refactor: thay số ma thuật bằng hằng số có tên
5749014 refactor: xóa import thừa và mã chết
95900e9 test: characterization test cho invoice_text
fc90404 fix(D7): so khớp chính xác toàn bộ tên khách hàng
02ac64b fix(D5): không để tổng sau giảm nhỏ hơn 0 với FIXED50
8b18bed fix(D2): chỉ cho phép hủy đơn ở trạng thái new hoặc paid
24b2a8f test(D5,D7): thêm test cho FIXED50 không âm và tìm tên khách chính xác
5a3fae0 merge: gộp ngan vào main
575cf63 merge: gộp Thuong vào main
73353b3 merge: gộp fix-d1-d2 vào main
c5b7ac2 merge: gộp TAN và fix-d1-d2 vào main
b171aaa fix(D1-D2): sua loi D1 va D2
0d8caa7 Update test_found_defects.py
d8dc914 merge: gộp main vào TAN
3f23ddf fix(D6): làm tròn tổng thanh toán 2 chữ số thập phân ở bước cuối
bf04598 test(D6): kiểm tra làm tròn 2 chữ số thập phân ở bước cuối
dca4cb5 fix(D5): bỏ qua mã giảm giá không hợp lệ thay vì ném KeyError
dcc73f3 test(D5): kiểm tra mã giảm giá không hợp lệ không giảm và không lỗi
e6c0fe6 README.md
a8931cb fix(D10): đóng tệp bằng with trong load_orders
ca247a3 chore: bỏ __pycache__ khỏi kho và thêm .gitignore
```
