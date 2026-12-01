# Phản biện mã do AI viết: báo cáo khách hàng thân thiết

## 1. Các bộ dữ liệu thử

| Bộ | Dữ liệu (buyers, min_orders) | Kết quả đúng | Kết quả của mã AI | Đúng / Sai | Sau khi sửa (hàm 1 / hàm 2) |
|---|---|---|---|---|---|
| 1 |["KH01", "KH01"], 2 | ["KH01"]| []| Sai| ["KH01"] / ["KH01"]|
| 2 | ["KH02", "KH01", "KH02", "KH01"], 1| ["KH01", "KH02"]| ["KH02", "KH01"]| Sai | ["KH01", "KH02"] / ["KH01", "KH02"]|
| 3 | ["KH03", "KH03", "KH03", "KH01"], 2| ["KH03"]| ["KH03"]| Đúng | ["KH03"] / ["KH03"]|
| 4 | ["KH04", "KH02", "KH04", "KH02", "KH01"], 1| ["KH02", "KH04"]| ["KH04", "KH02"]| Sai| ["KH02", "KH04"] / ["KH02", "KH04"]|
| 5 | ["KH01"], 1| ["KH01"]| [] | SAI | ["KH01"] / ["KH01"]|
| 6 | [], 1| []| []| Đúng| [] / []|
Kết luận: Mã AI có hai lỗi chức năng là điều kiện so sánh sai và không sắp xếp kết quả. Ngoài ra, thuật toán còn có lỗi về hiệu năng và phân tích độ phức tạp.
## 2. Các lỗi tìm được

| Lỗi | Bộ dữ liệu làm lộ lỗi | Dòng lệnh gây lỗi | Nguyên nhân |
|---|---|---|---|
| 1 | Bộ 1|buyers.count(b) > min_orders| Dùng > thay vì >=, khiến khách có đúng số đơn tối thiểu bị loại.|
| 2 | Bộ 2|result.append(b) và return result | Kết quả được thêm theo thứ tự xuất hiện trong buyers, không theo thứ tự mã khách  hàng.|
| 3 | Bộ thử nhỏ gồm 3 khách khác nhau| buyers.count(b) và b not in result| Hai thao tác đều có thể duyệt danh sách. Chúng không phải O(1), khiến thời gian chạy có thể lên O(n²). Bộ nhớ result cũng không phải O(1).|

### Chạy tay lỗi 1
buyers = ["KH01", "KH01"]
min_orders = 2

Kết quả đúng: ["KH01"]
Kết quả thực tế: [].

Nguyên nhân: Điều kiện 2 > 2 là False. Phải sửa thành 2 >= 2.
### Chạy tay lỗi 2
buyers = ["KH02", "KH01", "KH02", "KH01"]
min_orders = 1

Kết quả đúng: ["KH01", "KH02"].
Kết quả thực tế: ["KH02", "KH01"].

Nguyên nhân: Hàm chỉ thêm khách vào cuối danh sách, không sắp xếp. Cần sử dụng result.sort() trước khi trả về.
### Chạy tay lỗi 3
buyers = ["KH01", "KH02", "KH03"]
min_orders = 0

điều kiện count(b) > 0 luôn đúng.
## 3. Độ phức tạp thật của mã AI

Số lần so sánh của count() với n đơn của n khách khác nhau:
- Vòng lặp chạy n lần.
- Mỗi lần count() duyệt n phần tử.
- Tổng cộng n² lần so sánh.

Số lần so sánh của `in result`:
- Trong trường hợp xấu nhất, result có n khách khác nhau.
Tổng số lần so sánh tối đa = n(n - 1) / 2

Big-O thời gian: ... ; bộ nhớ phụ: ...
- Thời gian: O(n²).
- Bộ nhớ phụ: O(n), vì danh sách result có thể chứa tối đa n khách hàng.
- Sắp xếp kết quả sau khi sửa mất thêm O(n log n), nhưng không làm thay đổi độ phức tạp tổng thể O(n²).

Thời gian đo với 50.000 đơn: ... giây (Python ..., máy ...)
Sử dụng dữ liệu gồm 50.000 đơn, tương ứng với 1.000 mã khách hàng khác nhau, mỗi mã xuất hiện 50 lần. Ngưỡng là 10 đơn.
Hàm AI đã sửa (hàm 1): khoảng 26,88 giây.
Hàm dictionary (hàm 2): khoảng 0,005 giây.
## 4. Nhật ký giữ – sửa – loại bỏ

| Phần trong mã của AI | Quyết định (giữ / sửa / loại bỏ) | Lý do |
|---|---|---|
| Vòng lặp `for b in buyers` | Giữ|Dễ hiểu |
| `buyers.count(b) > min_orders` |Sửa |Thay > bằng >= để đáp ứng yêu cầu từ min_orders |
| `b not in result` và `append` |Sửa | Giải pháp mới chỉ thêm mỗi khách một lần bằng cách duyệt các khóa dictionary.|
| Giá trị trả về `result` | Sửa| Cần sắp xếp tăng dần bằng result.sort() trước khi trả về.|
| Lời giải thích "O(n), bộ nhớ phụ O(1)" | Loại bỏ| Phân tích sai. Hàm ban đầu có thời gian O(n²), bộ nhớ phụ O(n).|

## 5. Giải pháp thứ hai

Ý tưởng:
Sử dụng dictionary để lưu số đơn của từng khách hàng.
Mã giả:
Hàm loyal_customers_fast(buyers, min_orders):

    Tạo dictionary counts rỗng

    Duyệt từng mã khách b trong buyers:
        Nếu b đã có trong counts:
            Tăng counts[b] lên 1
        Ngược lại:
            Gán counts[b] = 1

    Tạo danh sách result rỗng

    Duyệt từng mã khách b trong counts:
        Nếu counts[b] >= min_orders:
            Thêm b vào result

    Sắp xếp result tăng dần

    Trả về result

| Tiêu chí | Mã AI đã sửa | Giải pháp thứ hai |
|---|---|---|
| Thời gian (Big-O) |O(n²) | O(n + u log u), với u là số khách khác nhau; trường hợp xấu nhất O(n log n).|
| Bộ nhớ phụ (Big-O) |O(n) | O(u), với u là số khách khác nhau.|
| Thời gian đo với 50.000 đơn | Khoảng 26,88 giây| Khoảng 0,005 giây|
| Dễ đọc | Dễ hiểu vì sử dụng count() và in| Dễ đọc, cần hiểu thêm dictionary|
| Phù hợp với 100 đơn / 50.000 đơn |Phù hợp danh sách nhỏ; chậm khi dữ liệu lớn | Phù hợp cả danh sách nhỏ và lớn, đặc biệt hiệu quả với 50.000 đơn.|

Giải pháp chọn cho báo cáo quý và lý do:
sử dụng dictionary
Lý do:
- Báo cáo quý có thể phải xử lý số lượng đơn hàng lớn.
- Dictionary giúp đếm số đơn của từng khách hàng trong một lần duyệt danh sách.
- Không phải gọi count() lặp lại cho từng đơn.
- Thời gian chạy nhanh hơn đáng kể khi số lượng đơn tăng.
- Kết quả vẫn đảm bảo không trùng mã khách hàng và được sắp xếp tăng dần.