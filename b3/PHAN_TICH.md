# Phân tích và thiết kế: khung giờ cao điểm

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `parse_hour(text)` | str| số nguyên 0-23|  None nếu sai|
| `count_by_hour(times)` | list| tuple, counts là list 24 số đếm, invailid| dòng không hợp lệ tăng invailid lên 1|
| `peak_hour_message(times)` | list| str| thông báo|

## 2. Vì sao 24 ô đếm là đủ; các ô khác 0 sau kịch bản chạy thử

| Giờ | Số đơn |
|---|---| 
| 9| 1|
| 13| 2|
|20| 3|
|21| 2|

24 ô đếm đủ vì trong một ngày chỉ có 24 khung giờ
## 3. Các bước kiểm tra trong parse_hour
Kiểm tra đầu vào có phải kiểu chuỗi str không. Nếu không, trả về None.
Dùng strip() để loại bỏ khoảng trắng ở đầu và cuối chuỗi.
Kiểm tra độ dài chuỗi phải đúng 5 ký tự.
Kiểm tra ký tự ở vị trí thứ 2 phải là dấu :.
Kiểm tra 4 ký tự còn lại phải là chữ số.
Dùng int() chuyển phần giờ và phút sang số nguyên.
Kiểm tra giờ nằm trong khoảng 0 đến 23.
Kiểm tra phút nằm trong khoảng 0 đến 59.
Nếu tất cả điều kiện đều hợp lệ, trả về giờ.

- Phải kiểm tra độ dài và dấu : trước khi gọi int() vì chuỗi có thể thiếu ký tự, sai vị trí dấu phân cách hoặc chứa ký tự không phải số. Nếu chuyển đổi ngay có thể gây lỗi ValueError.
## 4. Mã giả của peak_hour_message
Gọi count_by_hour(times) để lấy list 24 ô đếm.
Khởi tạo số đơn cao nhất bằng 0.
Khởi tạo giờ cao điểm.
Duyệt lần lượt 24 giờ từ 0 đến 23.
Nếu số đơn tại giờ đang xét lớn hơn số đơn cao nhất:
Cập nhật số đơn cao nhất.
Cập nhật giờ cao điểm.
Nếu số đơn cao nhất bằng 0, trả về thông báo không có dữ liệu hợp lệ.
Ngược lại, trả về thông báo giờ cao điểm và số đơn.

Cách bảo đảm chọn giờ sớm hơn khi bằng nhau: Duyệt giờ theo thứ tự từ 0 đến 23 và chỉ cập nhật khi số đơn mới lớn hơn số đơn cao nhất (>), không dùng >=.
## 5. Độ phức tạp

| Hàm | Thời gian | Bộ nhớ phụ |
|---|---|---|
| `parse_hour` | O(1)| O(1)|
| `count_by_hour` | O(n)| O(1)|
| `peak_hour_message` | O(n)| O(1)|

So với cách lưu tất cả các giờ rồi sắp xếp:
Dùng 24 ô đếm tiết kiệm thời gian và bộ nhớ hơn vì không cần lưu từng đơn hàng và không cần sắp xếp.
## 6. Thêm khung giờ vắng nhất
Cần bổ sung một bước duyệt qua 24 ô đếm để tìm số đơn nhỏ nhất nhưng phải lớn hơn 0.

Độ phức tạp không thay đổi:
Thời gian vẫn là O(n), vì chỉ cần duyệt thêm 24 ô.
Bộ nhớ phụ vẫn là O(1), vì không cần thêm list lưu dữ liệu đơn hàng.