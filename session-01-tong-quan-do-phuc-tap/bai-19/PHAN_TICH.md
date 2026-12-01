# PHÂN TÍCH BÀI 19: CÔNG CỤ TRA CỨU ĐƠN HÀNG CSKH SHOPEE

## 1. Phân tích Input / Output & Các bẫy dữ liệu

### 1.1. Bốn hàm tra cứu
1. **`find_order(orders, code)`**
   - *Input:* `orders` (`list[dict]`), `code` (`str`, mã đơn đã viết hoa).
   - *Output:* `(vị trí từ 1, số đơn đã xét)` nếu tìm thấy; `(None, len(orders))` nếu không thấy (kể cả khi `orders` rỗng → `(None, 0)`).
   - *Cách làm:* Tìm kiếm tuần tự từ đầu danh sách, dừng ngay khi thấy.
   - *Trường hợp tốt nhất / xấu nhất:* Tốt nhất `O(1)` (đơn nằm ngay đầu danh sách, xét 1 đơn); xấu nhất `O(n)` (nằm ở cuối hoặc không tồn tại, xét đủ `n` đơn).

2. **`count_status(orders, status)`**
   - *Input:* `orders`, `status` (`str`).
   - *Output:* Số nguyên (`int`) là số đơn có trạng thái khớp `status` (không phân biệt hoa/thường).
   - *Cách làm:* Đưa `status` về chữ thường rồi duyệt qua toàn bộ `orders` để đếm.
   - *Tốt nhất / xấu nhất:* Luôn phải xét hết toàn bộ `n` đơn → cả tốt nhất và xấu nhất đều là `O(n)`.

3. **`orders_of(orders, buyer)`**
   - *Input:* `orders`, `buyer` (`str`).
   - *Output:* `list[str]` chứa các mã đơn của khách `buyer` theo đúng thứ tự trong `orders` (nếu khách chưa có đơn → `[]`).
   - *Cách làm:* Duyệt toàn bộ `orders`, so sánh `order["buyer"].lower() == buyer.lower()` rồi nối `order["code"]` vào kết quả.
   - *Tốt nhất / xấu nhất:* Luôn duyệt đủ `n` đơn → `O(n)`.

4. **`duplicate_codes(orders)`**
   - *Input:* `orders`.
   - *Output:* `list[str]` các mã đơn xuất hiện từ 2 lần trở lên, sắp xếp tăng dần, mỗi mã chỉ xuất hiện đúng 1 lần (`[]` nếu không có mã trùng hoặc `len(orders) < 2`).

### 1.2. Hàm `handle(orders, line)` và xử lý 5 bẫy
- **Bẫy 1 (Gõ vội):** Dùng `line.strip().split()` để tách từ, bỏ mọi khoảng trắng thừa. Tên lệnh `.upper()`, mã đơn `.upper()`, mã khách `.lower()`, riêng trạng thái ghép lại bằng `" ".join(parts[1:])`.
- **Bẫy 2 (Thiếu thông tin / lệnh lạ / dòng trống):**
  - Dòng trống → `"Chưa nhập lệnh."`
  - Thiếu tham số sau `TIM`/`DEM`/`KHACH` → `"Thiếu thông tin. Cú pháp: <LỆNH> <tham số>"`
  - Lệnh khác 4 lệnh trên → `"Lệnh không hợp lệ: <LỆNH>"`
- **Bẫy 3 (Không có kết quả):** Trả đúng thông báo mẫu (`Không tìm thấy ...`, `Khách ... chưa có đơn.`, `Không có mã đơn trùng.`).
- **Bẫy 4 (Mã xuất hiện 3+ lần):** Chỉ thêm vào danh sách kết quả nếu khác phần tử cuối cùng vừa thêm (`not duplicates or duplicates[-1] != codes[i]`).
- **Bẫy 5 (200.000 đơn < 3 giây, không sửa `orders`):** Trích xuất list mã mới và dùng `sorted(...)` (`O(n log n)`), không sửa list gốc.

---

## 2. Thiết kế `duplicate_codes` — So sánh 2 cách làm

| Tiêu chí | Cách 1: So sánh từng cặp (`O(n²)`) | Cách 2: Sắp xếp bản sao (`O(n log n)`) |
|---|---|---|
| **Ý tưởng** | Với mỗi đơn `i`, duyệt các đơn `j > i` để kiểm tra trùng | Trích danh sách mã, sắp xếp tăng dần bằng `sorted()`, các mã trùng sẽ đứng cạnh nhau rồi duyệt 1 lần |
| **Số phép so sánh với `n = 200.000`** | `~200.000² / 2 = 2 × 10¹⁰` phép (chạy hàng chục phút, **vượt xa 3 giây**) | `~200.000 × log₂(200.000) ≈ 3,5 × 10⁶` phép (chạy **~0,02–0,03 giây**) |
| **Bộ nhớ phụ** | `O(k)` (chỉ lưu kết quả) | `O(n)` (lưu bản sao danh sách mã) |
| **Thứ tự tăng dần** | Phải sắp xếp kết quả ở cuối | Tự động tăng dần sẵn |

- **Lựa chọn:** Chọn **Cách 2 (Sắp xếp bản sao)** vì đáp ứng dễ dàng 200.000 đơn dưới 3 giây và đảm bảo danh sách gốc `orders` không bị thay đổi.

### Mã giả `duplicate_codes(orders)`
```text
HÀM duplicate_codes(orders):
    NẾU len(orders) < 2: TRẢ VỀ []
    codes ← sorted([order["code"] với mọi order trong orders])
    duplicates ← []
    VỚI i TỪ 1 ĐẾN len(codes) - 1:
        NẾU codes[i] == codes[i - 1]:
            # Chỗ bảo đảm mỗi mã xuất hiện 3+ lần chỉ ghi đúng 1 lần:
            NẾU duplicates rỗng HOẶC duplicates[cuối] != codes[i]:
                thêm codes[i] vào duplicates
    TRẢ VỀ duplicates
```

---

## 3. Bảng độ phức tạp Big-O của 4 hàm tra cứu (theo `n = len(orders)`)

| Hàm | Thời gian (Tốt nhất) | Thời gian (Xấu nhất) | Bộ nhớ phụ |
|---|---|---|---|
| `find_order` | `O(1)` | `O(n)` | `O(1)` |
| `count_status` | `O(n)` | `O(n)` | `O(1)` |
| `orders_of` | `O(n)` | `O(n)` | `O(n)` *(xấu nhất khi mọi đơn đều của 1 khách)* |
| `duplicate_codes` | `O(n log n)` | `O(n log n)` | `O(n)` |

---

## 4. Nghiên cứu mở rộng: `dict` và `collections.Counter`

### 4.1. Vì sao tra một khóa trong `dict` thường không phải duyệt cả danh sách?
- Trong Python, `dict` (và `collections.Counter`, vốn kế thừa từ `dict`) được cài đặt dựa trên **bảng băm (Hash Table)**.
- Khi tra cứu một khóa `key`, Python dùng **hàm băm (`hash(key)`)** để tính trực tiếp chỉ số ô nhớ chứa khóa đó thay vì phải dò lần lượt từ phần tử đầu tới cuối như `list`.
- Nhờ vậy, thao tác tra cứu và cập nhật số đếm trong `dict`/`Counter` chỉ tốn trung bình **`O(1)`** (trường hợp xấu nhất hiếm gặp khi đụng độ băm nhiều là `O(n)`). Vì thế đếm tần suất `n` mã đơn bằng `Counter` có độ phức tạp trung bình là **`O(n)`**.

### 4.2. Đo thực nghiệm bằng `timeit` (`nghien_cuu.py`)
- **Môi trường:** Python `3.13.15` trên `Windows 11` · `n = 200.000` đơn (có `50.000` mã trùng, thứ tự không tăng dần), trung bình 3 lần chạy.

| Cách cài đặt | Độ phức tạp lý thuyết | Thời gian đo (200.000 đơn) | Có giữ thứ tự tăng dần? |
|---|---:|---:|---|
| Sắp xếp bản sao (`cskh.py`, Timsort) | `O(n log n)` | 0.0227 giây | Có |
| `collections.Counter` (chưa sắp xếp) | `O(n)` | 0.0266 giây | **Không** |
| `Counter` + `sorted(...)` kết quả trùng | `O(n + k log k)` | 0.0288 giây | Có |

### 4.3. Nhận xét về thứ tự và giải pháp
- **`Counter` có giữ thứ tự tăng dần không?** **Không.** Từ Python 3.7 trở đi, `dict` và `Counter` giữ **thứ tự xuất hiện lần đầu trong dữ liệu đầu vào** (insertion order), chứ không tự sắp xếp theo giá trị khóa.
- **Cần làm thêm gì?** Sau khi lọc ra các mã có `count >= 2`, cần gọi thêm `sorted(...)` trên danh sách các mã trùng đó (`O(k log k)` với `k` là số mã trùng) để đảm bảo kết quả xếp tăng dần đúng yêu cầu nghiệp vụ.
- *Lưu ý thực nghiệm thú vị:* Với dữ liệu 200.000 mã dạng chuỗi có quy luật (khối tăng/giảm sẵn), thuật toán **Timsort** của Python (`sorted()`) tối ưu rất tốt bằng C nên chạy nhanh ngang ngửa thậm chí nhỉnh hơn `Counter` một chút do `Counter` tốn thêm chi phí băm từng chuỗi.

### 4.4. Nguồn tham khảo
- Tài liệu chính thức Python — *Built-in Types (`dict`)* & *`collections.Counter`*: https://docs.python.org/3/library/collections.html#collections.Counter
- Python Wiki — *TimeComplexity*: https://wiki.python.org/moin/TimeComplexity
- *Ghi chú AI (AI-1):* Có tham khảo giải thích về cơ chế bảng băm (`hash table`) của `dict`/`Counter` và tự viết `nghien_cuu.py` để chạy `timeit` kiểm chứng trực tiếp trên máy.
