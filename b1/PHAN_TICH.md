# Phân tích lỗi: tra cứu đơn hàng theo mã

## 1. Các giá trị của i với danh sách 4 đơn; đơn không bao giờ được xét
- today có 4 đơn, len(orders) - 1 = 3 nên i<3. Biến i chạy giá trị 0,1,2. Đơn ở vị trí cuối không được xét
## 2. Bảng chạy tay lần tra DH0903

| Lượt | i | checked | Đơn đang xét | Ghi chú |
|------|---|---------|--------------|---------|
| 1    |0  | 1       | DH0901       | Không trùng mã, tăng i|
| 2    |1  | 1       | DH0902       | Đơn đã hủy, continue|
| 3    |1  | 1       | DH0902       | vòng lặp đã bỏ qua, không tăng i|
Lặp vô hạn

Vì sao vòng lặp không dừng: khi gặp đơn hàng có trạng thái huỷ, continue bỏ qua các lệnh phía dưới gồm i+=1, i < len(orders) - 1 luôn đúng

## 3. Dòng lệnh bỏ qua i += 1 và cách viết lại thân vòng lặp
continue bỏ qua các lệnh phía dưới
Viết lại: 
while i < len(orders):
        checked += 1
        if orders[i]["status"] != "Đã hủy":
            if orders[i]["code"] == code:
                return i, checked
        i += 1

## 4. Đơn đã hủy có được cộng vào checked không
- Trong mã hiện tại, đơn đã hủy chưa được cộng vào `checked`, vòng lặp vô hạn
## 5. Tra mã DH0902 phải trả về gì
(None, 2)
DH0902 ở vị trí 1 có trạng thái "Đã hủy".
Đơn đã hủy không tính là đơn tìm thấy.
Chương trình chỉ tính các đơn hợp lệ đã xét: DH0901 và DH0903, nên checked = 2

## 6. Số đơn đã xét trong trường hợp tốt nhất và xấu nhất
Trường hợp tốt nhất: checked = 1, đơn cần tìm là đơn đầu tiên trong danh sách.
Trường hợp xấu nhất: checked = n, phải kiểm tra tất cả n đơn hàng
## 7. Ba bộ dữ liệu thử

| Bộ | Dữ liệu | Kết quả mong đợi | Kết quả sau khi sửa |
|---|---|---|---|
| Mã có | week, tìm DH0903| (2, 3)| (2, 3)|
| Mã không có | week, tìm DH9999| (None, 2)| (None, 2)|
| Danh sách rỗng | [], tìm DH1001| (None, 0)| (None, 0)|
