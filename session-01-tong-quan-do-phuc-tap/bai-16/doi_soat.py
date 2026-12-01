"""Đối soát danh sách đơn giữa hệ thống Shopee và đơn vị vận chuyển."""


def normalize_code(code):
    """Có sẵn: chuẩn hóa mã đơn (bỏ khoảng trắng hai đầu, chữ hoa)."""
    return code.strip().upper()


def same_orders_v1(ours, carrier):
    """Giải pháp 1 (Duyệt tìm & đánh dấu trên bản sao):
    - Ý tưởng: Chuẩn hóa bản sao của carrier, tạo mảng đánh dấu đã ghép.
      Với mỗi mã của ours (đã chuẩn hóa), tìm vị trí đầu tiên chưa được đánh dấu
      trong carrier có cùng mã để ghép cặp.
    - Độ phức tạp thời gian: O(n^2) (trường hợp xấu nhất).
    - Độ phức tạp bộ nhớ phụ: O(n) (lưu bản sao đã chuẩn hóa và mảng đánh dấu).
    """
    if len(ours) != len(carrier):
        return False

    carrier_norm = [normalize_code(code) for code in carrier]
    used = [False] * len(carrier_norm)

    for code in ours:
        target = normalize_code(code)
        found = False
        for i in range(len(carrier_norm)):
            if not used[i] and carrier_norm[i] == target:
                used[i] = True
                found = True
                break
        if not found:
            return False

    return True


def same_orders_v2(ours, carrier):
    """Giải pháp 2 (Chuẩn hóa & Sắp xếp bản sao rồi so sánh):
    - Ý tưởng: Nếu hai danh sách có cùng các mã với cùng số lần xuất hiện,
      thì sau khi chuẩn hóa và sắp xếp tăng dần, hai danh sách mới phải giống hệt nhau
      từng phần tử một.
    - Độ phức tạp thời gian: O(n log n) (do bước sắp xếp).
    - Độ phức tạp bộ nhớ phụ: O(n) (tạo hai bản sao đã chuẩn hóa và sắp xếp).
    """
    if len(ours) != len(carrier):
        return False

    ours_sorted = sorted(normalize_code(code) for code in ours)
    carrier_sorted = sorted(normalize_code(code) for code in carrier)
    return ours_sorted == carrier_sorted


def reconcile_message(ours, carrier):
    """Trả về thông báo đối soát, sử dụng giải pháp 2 (O(n log n)) để đáp ứng 50.000 đơn < 3 giây.
    - Độ phức tạp thời gian: O(n log n) khi cùng số đơn, O(1) khi khác số đơn hoặc rỗng.
    - Độ phức tạp bộ nhớ phụ: O(n).
    """
    if not ours and not carrier:
        return "Chưa có đơn để đối soát."
    if len(ours) != len(carrier):
        return f"Lệch: số đơn khác nhau ({len(ours)} và {len(carrier)})."
    if same_orders_v2(ours, carrier):
        return f"Khớp {len(ours)} đơn."
    return "Lệch: có mã đơn không khớp."


if __name__ == "__main__":
    ours = ["DH9001", "DH9002", "DH9003", "DH9004", "DH9005"]
    carrier = ["DH9003", " dh9001", "DH9005", "DH9002", "DH9004 "]
    print("Ngày 11/11:", same_orders_v1(ours, carrier), same_orders_v2(ours, carrier), "|", reconcile_message(ours, carrier))
    print("Thiếu một đơn:", reconcile_message(ours, carrier[:4]))
    twice = ["DH9001", "DH9001", "DH9002"]
    print("Trùng số lần khác nhau:", same_orders_v1(twice, ["DH9001", "DH9002", "DH9002"]), same_orders_v2(twice, ["DH9001", "DH9002", "DH9002"]))
    print("Sai một mã:", reconcile_message(ours, ["DH9003", "DH9001", "DH9005", "DH9002", "DH9006"]))
    print("Hai bên chưa có đơn:", reconcile_message([], []))
    print("List của đơn vị vận chuyển giữ nguyên:", carrier)
