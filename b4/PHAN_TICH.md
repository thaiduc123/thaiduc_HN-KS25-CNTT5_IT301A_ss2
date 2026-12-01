# Phân tích và thiết kế: ước lượng thời gian chạy báo cáo đêm

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `normalize(complexity)` | str| str | None|
| `estimate_steps(complexity, n)` | str, int| số bước int| None|
| `growth_ratio(complexity, n1, n2)` | str, int| tỉ lệ tăng float| None|
| `fits_window(complexity, n, steps_per_second, seconds)` | str, int| chuỗi thông báo| Thông báo|

## 2. Các bước chuẩn hóa
Dùng strip() và split() để loại bỏ khoảng trắng.
Dùng lower() để chuyển về chữ thường.
Thay ký hiệu ² thành ^2.
Chuẩn hóa chữ o đầu biểu thức thành O.
So sánh với các dạng chuẩn trong SUPPORTED

| Cách viết | Sau bước 1 | Sau bước 2 | ... | Kết quả |
|---|---|---|---|---|
| " o(log N) " |o(logN) | o(logN)| o(logN)| o(logN)|
| "O( n log n )" | O(nlogn)| O(nlogn)| O(nlogn)| O(nlogn)|
| "O(n²)" |O(n^2)| O(n^2)| O(n^2)| O(n^2)|

## 3. Mã giả của estimate_steps; vì sao dùng halvings
Hàm estimate_steps(complexity, n):

    c = normalize(complexity)

    Nếu c không hợp lệ hoặc n <= 0:
        Trả về None

    Nếu c = "O(1)":
        steps = 1

    Nếu c = "O(log n)":
        steps = halvings(n)

    Nếu c = "O(n)":
        steps = n

    Nếu c = "O(n log n)":
        steps = n * halvings(n)

    Nếu c = "O(n^2)":
        steps = n * n

    Nếu steps < 1:
        steps = 1

    Trả về steps

Vì sao sử dụng lại halvings() thay vì tự tính log?
- Hàm halvings() đã được cung cấp sẵn để đếm số lần chia đôi n.
- Sử dụng phép chia nguyên // 2, không cần thư viện math.
- Tránh sai lệch do tính toán số thực.
- Tái sử dụng code, tránh viết lại thuật toán.
- Đảm bảo O(log n) và O(n log n) có cùng cách tính số lần chia đôi.
## 4. growth_ratio của O(n) và O(log n)
Đối với O(n): Số bước bằng chính số lượng dữ liệu n.
Đối với O(log n): Số bước chỉ bằng số lần chia đôi
## 5. Độ phức tạp

| Hàm | Thời gian | Lý do |
|---|---|---|
| `halvings` | O(log n)| Mỗi vòng lặp chia n cho 2 nên số vòng lặp tăng theo số lần chia đôi n.|
| `estimate_steps` | O(log n)| Chuẩn hóa chuỗi mất O(k), trường hợp tốn nhiều vòng lặp nhất là gọi halvings(n)|
