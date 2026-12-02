# Phân tích và thiết kế: bảng doanh số TGDĐ

## 1 Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1  | Menu phụ 1 hoặc 2 kiểu str | Danh sách <STT> <Mã> | <Họ tên> | <Doanh số> triệu theo thứ tự gốc nếu chọn 1, giảm dần nếu chọn 2 | Bẫy 1: bằng nhau giữ thứ tự gốc, bảng gốc không đổi; Bẫy 3: Chưa có nhân viên nào.; Bẫy 4: Lựa chọn không hợp lệ. |
| 2 | Menu phụ 1 hoặc 2 kiểu str; thao tác 1 nhập mã NV kiểu str và doanh số thêm kiểu str chuyển int dương; thao tác 2 nhập mã NV kiểu str | Thao tác 1: cộng doanh số vào nhân viên tương ứng; thao tác 2: xóa nhân viên khỏi danh sách | Bẫy 2: Lỗi: Không có nhân viên <MÃ> khi sai mã, thông báo lỗi số nguyên dương theo docstring khi sai số, bảng giữ nguyên; Bẫy 4: Lựa chọn không hợp lệ. |
| 3 | Không nhập thêm, duyệt danh sách staff kiểu list | Hai dòng Cao nhất: <Mã> | <Họ tên> | <Doanh số> triệu và Thấp nhất: <Mã> | <Họ tên> | <Doanh số> triệu | Bẫy 1: bằng nhau lấy người đứng trước; Bẫy 3: Chưa có nhân viên nào. |
| 4  | Menu phụ 1 hoặc 2 kiểu str; thống kê 1 nhập ngưỡng KPI kiểu str chuyển int dương; thống kê 2 không nhập thêm | Thống kê 1: Đạt KPI <ngưỡng> triệu: <số_đạt>/<tổng> nhân viên.; thống kê 2: Doanh số trung bình: <giá_trị> triệu làm tròn 1 số lẻ với dấu phẩy | Bẫy 2: thông báo lỗi số nguyên dương theo docstring khi KPI sai; Bẫy 3: Chưa có nhân viên nào., không chia cho 0; Bẫy 4: Lựa chọn không hợp lệ. |
| Menu chính, menu phụ | Menu chính 1 đến 5 kiểu str, menu phụ 1 hoặc 2 kiểu str | Điều hướng đúng chức năng; chọn 5 in Đã chốt bảng doanh số. Tạm biệt! và thoát | Bẫy 4: menu chính in Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.; menu phụ in Lựa chọn không hợp lệ. |

## 2. Luồng chương trình

1 Khởi tạo danh sách mẫu staff từ hàm make_staff
2 Lặp vô hạn: in menu chính từ 1 đến 5 và đọc lựa chọn người dùng
3 Chọn 1: kiểm tra danh sách rỗng; nếu có dữ liệu thì đọc menu phụ, chọn 1 in thứ tự gốc, chọn 2 in bản sao xếp hạng giảm dần, nhập sai in Lựa chọn không hợp lệ
4 Chọn 2: đọc menu phụ, chọn 1 kiểm tra mã tồn tại và số nguyên dương rồi cộng doanh số, chọn 2 kiểm tra mã tồn tại rồi xóa nhân viên, nhập sai in Lựa chọn không hợp lệ; gặp lỗi chỉ báo lỗi và giữ nguyên bảng, không dừng chương trình
5 Chọn 3: kiểm tra danh sách rỗng; nếu có dữ liệu thì gọi best_and_worst duyệt 1 lượt và in Cao nhất, Thấp nhất
6 Chọn 4: kiểm tra danh sách rỗng; nếu có dữ liệu thì đọc menu phụ, chọn 1 kiểm tra KPI nguyên dương rồi đếm số người đạt, chọn 2 tính trung bình định dạng 1 chữ số thập phân dấu phẩy, nhập sai in Lựa chọn không hợp lệ
7 Chọn 5: in Đã chốt bảng doanh số Tạm biệt! và thoát vòng lặp; nếu menu chính nhập ngoài 1 đến 5 thì in Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5 và lặp lại

## 3 Xếp hạng: sort() hay sorted()

 Thứ tự bảng gốc: phương thức sort sắp xếp tại chỗ làm thay đổi thứ tự danh sách staff, còn hàm sorted tạo danh sách mới nên giữ nguyên thứ tự bảng gốc
 Bộ nhớ phụ: phương thức sort tốn tối đa O(n) cho mảng tạm của Timsort, còn hàm sorted tốn thêm O(n) để cấp phát danh sách kết quả mới
 Lựa chọn: chọn hàm sorted với khóa là doanh số và đảo ngược thứ tự vì giữ nguyên bảng gốc dùng để chấm công và giữ đúng thứ tự khi doanh số bằng nhau nhờ tính ổn định của Timsort

## 4 Cao nhất và thấp nhất trong một lượt

| Cách | Big-O thời gian | Bộ nhớ phụ |
|---|---|---|
| Một lượt duyệt | O(n) | O(1) |
| Sắp xếp rồi lấy đầu, cuối | O(n log n) | O(n) |

So với cách sắp xếp tốn O(n log n) thời gian và O(n) bộ nhớ, cách duyệt một lượt chỉ dùng 2 biến lưu kết quả nên tối ưu hơn về cả tốc độ O(n) lẫn bộ nhớ O(1), đồng thời giữ người đứng trước khi bằng doanh số