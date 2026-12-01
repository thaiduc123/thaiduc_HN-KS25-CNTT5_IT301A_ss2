# Phân tích lỗi: chia lô đơn hàng cho kho

## 1. Kiểu dữ liệu của batch / 2; biểu thức chia đôi làm tròn lên
phép / trả về kiểu float
batch = (batch + 1) // 2
## 2. Chạy tay 1.000 đơn, sức chứa 500

| Lượt | batch trước | Điều kiện batch >= capacity | batch sau |
|---   |---          |---                          |---        |
| 1    | 1000        |True                         | 500        |
|2     | 500         |True                         | 250

khi batch = 500, điều kiện 500 >= 500 vẫn đúng.
Nhưng 500 đơn đã bằng đúng sức chứa tối đa, không cần chia tiếp
Cách sửa điều kiện: đổi thành while batch > capacity

## 3. Vì sao capacity = 0 làm vòng lặp không dừng

| Lượt | batch |
|---|---|
| 1 | 100|
|2  | 50|
|3  |25|

vòng lặp không dừng: batch >= 0, mỗi lần chia 2, batch giảm nhưng luôn > 0, đk luôn đúng
Kiểm tra cần thêm trước vòng lặp:if capacity <= 0

## 4. Số lần chia đôi theo n

| n | Số lần chia |
|---|---|
| 1.000 | 1|
| 10.000 | 5|
| 100.000 | 8|
| 1.000.000 | 11|
Khi số đơn hàng tăng 10 lần, số lần chia chỉ tăng 5 lần
## 5. Vì sao là O(log n)
trong mỗi vòng lặp, số đơn hàng được giảm đi khoảng một nửa
Không cần ghi cơ số vì Big-O bỏ qua hệ số hằng số, bao gồm cả hệ số chuyển đổi giữa các cơ số logarit
## 6. Ước lượng với 8.000.000 đơn
14 lần chia
