
SUPPORTED = ["O(1)", "O(log n)", "O(n)", "O(n log n)", "O(n^2)"]
def normalize(complexity):
    """Chuẩn hóa cách viết độ phức tạp."""
    s = "".join(complexity.split())
    s = s.lower()
    s = s.replace("²", "^2")
    s = s.replace("o(", "O(")
    if s == "O(1)":
        return "O(1)"
    elif s == "O(logn)":
        return "O(log n)"
    elif s == "O(n)":
        return "O(n)"
    elif s == "O(nlogn)":
        return "O(n log n)"
    elif s == "O(n^2)":
        return "O(n^2)"
    return None

def halvings(n):
    """Đếm số lần chia đôi n cho đến khi còn 1."""
    count = 0
    while n > 1:
        n = n // 2
        count += 1
    return count


def estimate_steps(complexity, n):
    """Ước lượng số bước theo độ phức tạp."""
    c = normalize(complexity)

    if c is None or n <= 0:
        return None

    if c == "O(1)":
        steps = 1
    elif c == "O(log n)":
        steps = halvings(n)
    elif c == "O(n)":
        steps = n
    elif c == "O(n log n)":
        steps = n * halvings(n)
    elif c == "O(n^2)":
        steps = n * n
    else:
        return None

    if steps < 1:
        steps = 1

    return steps


def growth_ratio(complexity, n1, n2):
    """Tính tỉ lệ tăng số bước."""
    steps1 = estimate_steps(complexity, n1)
    steps2 = estimate_steps(complexity, n2)

    if steps1 is None or steps2 is None:
        return None

    return round(steps2 / steps1, 1)


def fits_window(complexity, n, steps_per_second, seconds):
    """Kiểm tra báo cáo có chạy kịp khung giờ không."""
    c = normalize(complexity)

    if c is None:
        return "Không hỗ trợ độ phức tạp " + complexity.strip() + "."

    if n <= 0:
        return "Số lượng dữ liệu phải lớn hơn 0."

    needed = estimate_steps(c, n)
    allowed = steps_per_second * seconds

    if needed <= allowed:
        return f"Kịp: cần khoảng {needed} bước, khung giờ cho phép {allowed} bước."

    exceeded = needed - allowed
    return f"Không kịp: cần khoảng {needed} bước, vượt {exceeded} bước."


if __name__ == "__main__":
    for c in SUPPORTED:
        print(f"{c:10s} n = 1.000.000:", estimate_steps(c, 1000000))
    print("Tăng khi n từ 1.000 lên 10.000, O(n^2):", growth_ratio("O(n^2)", 1000, 10000))
    print("Tăng khi n từ 1.000 lên 10.000, O(log n):", growth_ratio("o(log N)", 1000, 10000))
    print("O(n log n) với n = 1:", estimate_steps("O(n log n)", 1))
    print(fits_window("O(n log n)", 2000000, 10000000, 7200))
    print(fits_window("O(n²)", 2000000, 10000000, 7200))
    print(fits_window("O(2^n)", 50, 10000000, 7200))
    print(fits_window("O(n)", 0, 10000000, 7200))
