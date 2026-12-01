
"""Tìm khung giờ cao điểm đặt hàng của gian hàng trên Shopee."""


def parse_hour(text):
    if not isinstance(text, str):
        return None

    text = text.strip()

    if len(text) != 5 or text[2] != ":":
        return None

    if not ("0" <= text[0] <= "9"
            and "0" <= text[1] <= "9"
            and "0" <= text[3] <= "9"
            and "0" <= text[4] <= "9"):
        return None

    hour = int(text[0:2])
    minute = int(text[3:5])

    if hour > 23 or minute > 59:
        return None

    return hour


def count_by_hour(times):
    counts = [0] * 24
    invalid = 0

    for time in times:
        hour = parse_hour(time)

        if hour is None:
            invalid += 1
        else:
            counts[hour] += 1

    return counts, invalid


def peak_hour_message(times):
    counts, invalid = count_by_hour(times)

    max_count = 0
    peak_hour = -1

    for i in range(24):
        if counts[i] > max_count:
            max_count = counts[i]
            peak_hour = i

    if peak_hour == -1:
        return f"Chưa có đơn hàng hợp lệ. Bỏ qua {invalid} dòng lỗi."
    return f"Giờ cao điểm: {peak_hour:02d}:00 - {peak_hour:02d}:59 ({max_count} đơn). Bỏ qua {invalid} dòng lỗi."

def generate_times():
    for i in range(200000):
        yield "20:15"


if __name__ == "__main__":
    times = (
        "20:15", " 09:05 ", "20:47", "13:30",
        "24:10", "21:02", "07:60", "20:59",
        "9:05", "13:01", "21:40"
    )

    print('parse_hour(" 09:05 "):', parse_hour(" 09:05 "),
          '| parse_hour("24:10"):', parse_hour("24:10"))

    counts, invalid = count_by_hour(times)

    print("Số đơn lúc 20 giờ:", counts[20],
          "| số dòng lỗi:", invalid)

    print(peak_hour_message(times))
    print(peak_hour_message(("13:10", "08:00", "13:55", "08:30")))
    print(peak_hour_message(("00:05", "23:59", "00:40")))
    print(peak_hour_message(("25:00", "ab:cd")))
    print(peak_hour_message(()))

    counts, invalid = count_by_hour(generate_times())
    print("Kiểm tra 200.000 đơn:", counts[20], invalid)

