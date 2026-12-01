"""Nghiên cứu mở rộng: So sánh duplicate_codes dùng sắp xếp (O(n log n))
với collections.Counter (O(n)) trên 200.000 đơn hàng.
"""
import platform
import timeit
from collections import Counter
from cskh import duplicate_codes


def duplicate_codes_counter_raw(orders):
    """Dùng Counter để đếm tần suất mã đơn (O(n)), chưa sắp xếp kết quả."""
    counts = Counter(order["code"] for order in orders)
    return [code for code, cnt in counts.items() if cnt >= 2]


def duplicate_codes_counter_sorted(orders):
    """Dùng Counter (O(n)) rồi sắp xếp các mã trùng tăng dần (O(k log k))."""
    counts = Counter(order["code"] for order in orders)
    return sorted(code for code, cnt in counts.items() if cnt >= 2)


if __name__ == "__main__":
    n = 200_000
    # Tạo dữ liệu 200.000 đơn có 50.000 mã trùng, thứ tự không tăng dần
    big_orders = [
        {"code": f"DH{(150_000 - (i % 150_000)):06d}", "buyer": "k", "status": "Đã giao"}
        for i in range(n)
    ]

    t_sort = timeit.timeit(lambda: duplicate_codes(big_orders), number=3) / 3
    t_counter_raw = timeit.timeit(lambda: duplicate_codes_counter_raw(big_orders), number=3) / 3
    t_counter_sorted = timeit.timeit(lambda: duplicate_codes_counter_sorted(big_orders), number=3) / 3

    res_sort = duplicate_codes(big_orders)
    res_raw = duplicate_codes_counter_raw(big_orders)
    res_counter_sorted = duplicate_codes_counter_sorted(big_orders)

    print(f"Python: {platform.python_version()} | OS: {platform.system()} {platform.release()}")
    print(f"Số đơn: {n:,} | Số mã trùng: {len(res_sort):,}")
    print(f"- Sắp xếp bản sao (cskh.py):        {t_sort:.4f} giây")
    print(f"- Counter (chưa sắp xếp):           {t_counter_raw:.4f} giây")
    print(f"- Counter + sorted(kết quả trùng):  {t_counter_sorted:.4f} giây")
    print(f"- Counter raw có tăng dần không?    {res_raw == res_sort}")
    print(f"- Counter + sorted có khớp 100%?    {res_counter_sorted == res_sort}")
