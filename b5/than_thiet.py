
def loyal_customers(buyers, min_orders):
    """Đếm bằng count(), trả về mã khách đủ số đơn, sắp xếp tăng dần."""
    result = []

    for b in buyers:
        if buyers.count(b) >= min_orders and b not in result:
            result.append(b)

    result.sort()
    return result


def loyal_customers_fast(buyers, min_orders):
    """Sao chép, sắp xếp rồi đếm các mã khách hàng liên tiếp."""
    temp = buyers.copy()
    temp.sort()

    result = []
    i = 0

    while i < len(temp):
        count = 1
        j = i + 1

        while j < len(temp) and temp[j] == temp[i]:
            count += 1
            j += 1

        if count >= min_orders:
            result.append(temp[i])

        i = j

    return result


if __name__ == "__main__":
    buyers = ["KH02", "KH01", "KH02", "KH03", "KH01", "KH02"]
    min_orders = 2

    print("Hàm 1:", loyal_customers(buyers, min_orders))
    print("Hàm 2:", loyal_customers_fast(buyers, min_orders))
    print("Danh sách ban đầu:", buyers)
