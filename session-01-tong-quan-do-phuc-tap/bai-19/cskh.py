"""Công cụ tra cứu bằng dòng lệnh cho bộ phận chăm sóc khách hàng của Shopee."""


def find_order(orders, code):
    """Tìm kiếm tuần tự mã đơn trong orders, dừng ngay khi thấy.
    - Trả về: (vị trí tính từ 1, số đơn đã xét); nếu không thấy trả về (None, len(orders)).
    - Độ phức tạp thời gian: Tốt nhất O(1), Xấu nhất O(n).
    - Độ phức tạp bộ nhớ phụ: O(1).
    """
    for idx, order in enumerate(orders, start=1):
        if order["code"] == code:
            return (idx, idx)
    return (None, len(orders))


def count_status(orders, status):
    """Đếm số đơn có trạng thái status, không phân biệt chữ hoa/thường.
    - Độ phức tạp thời gian: O(n).
    - Độ phức tạp bộ nhớ phụ: O(1).
    """
    target = status.lower()
    count = 0
    for order in orders:
        if order["status"].lower() == target:
            count += 1
    return count


def orders_of(orders, buyer):
    """Liệt kê danh sách mã đơn của khách buyer, giữ đúng thứ tự trong orders.
    - Độ phức tạp thời gian: O(n).
    - Độ phức tạp bộ nhớ phụ: O(k) với k là số đơn của khách (xấu nhất O(n)).
    """
    target = buyer.lower()
    result = []
    for order in orders:
        if order["buyer"].lower() == target:
            result.append(order["code"])
    return result


def duplicate_codes(orders):
    """Tìm các mã đơn xuất hiện từ 2 lần trở lên, xếp tăng dần, mỗi mã một lần.
    - Ý tưởng: Trích xuất danh sách mã đơn và sắp xếp tăng dần; các mã trùng nhau sẽ nằm
      cạnh nhau. Duyệt một lần để gom các mã lặp mà không ghi trùng kết quả.
    - Không sửa list orders gốc; không dùng set, dict hay collections.
    - Độ phức tạp thời gian: O(n log n).
    - Độ phức tạp bộ nhớ phụ: O(n).
    """
    if len(orders) < 2:
        return []

    codes = sorted(order["code"] for order in orders)
    duplicates = []
    for i in range(1, len(codes)):
        if codes[i] == codes[i - 1]:
            if not duplicates or duplicates[-1] != codes[i]:
                duplicates.append(codes[i])
    return duplicates


def handle(orders, line):
    """Phân tích và xử lý một dòng lệnh tra cứu CSKH, trả về chuỗi thông báo."""
    parts = line.strip().split()
    if not parts:
        return "Chưa nhập lệnh."

    command = parts[0].upper()

    if command == "TIM":
        if len(parts) < 2:
            return "Thiếu thông tin. Cú pháp: TIM <mã đơn>"
        code = parts[1].upper()
        pos, checked = find_order(orders, code)
        if pos is None:
            return f"Không tìm thấy {code} (đã xét {checked} đơn)."
        status = orders[pos - 1]["status"]
        return f"Đơn {code}: {status} (vị trí {pos}, đã xét {checked} đơn)."

    if command == "DEM":
        if len(parts) < 2:
            return "Thiếu thông tin. Cú pháp: DEM <trạng thái>"
        status = " ".join(parts[1:])
        total = count_status(orders, status)
        return f'Có {total} đơn "{status}".'

    if command == "KHACH":
        if len(parts) < 2:
            return "Thiếu thông tin. Cú pháp: KHACH <mã khách>"
        buyer = parts[1].lower()
        found_codes = orders_of(orders, buyer)
        if not found_codes:
            return f"Khách {buyer} chưa có đơn."
        return f"Khách {buyer} có {len(found_codes)} đơn: {', '.join(found_codes)}."

    if command == "TRUNG":
        dups = duplicate_codes(orders)
        if not dups:
            return "Không có mã đơn trùng."
        return f"Có {len(dups)} mã đơn trùng: {', '.join(dups)}."

    return f"Lệnh không hợp lệ: {command}"


if __name__ == "__main__":
    orders = [
        {"code": "DH1001", "buyer": "an.nguyen", "status": "Đang giao"},
        {"code": "DH1002", "buyer": "binh.tran", "status": "Đã giao"},
        {"code": "DH1003", "buyer": "an.nguyen", "status": "Chờ lấy hàng"},
        {"code": "DH1004", "buyer": "chi.le", "status": "Đang giao"},
        {"code": "DH1002", "buyer": "binh.tran", "status": "Đã giao"},
        {"code": "DH1005", "buyer": "an.nguyen", "status": "Đã hủy"},
    ]
    for line in ["TIM dh1004", "TIM DH9999", "  dem   đang giao ", "KHACH An.Nguyen", "KHACH dung.pham",
                 "TRUNG", "TIM", "XOA DH1001", ""]:
        print(">", line)
        print(handle(orders, line))
