# PHÂN TÍCH BÀI 16: ĐỐI SOÁT ĐƠN HÀNG GIỮA SHOPEE VÀ ĐƠN VỊ VẬN CHUYỂN

## 1. Phân tích Input / Output

### 1.1. Hàm `same_orders_v1(ours, carrier)` và `same_orders_v2(ours, carrier)`
- **Input:**
  - `ours`: danh sách (`list[str]`) mã đơn của Shopee.
  - `carrier`: danh sách (`list[str]`) mã đơn của đơn vị vận chuyển (có thể khác thứ tự, chứa chữ thường hoặc thừa khoảng trắng đầu/cuối).
- **Output:** `bool` (`True` nếu hai danh sách có cùng các mã đơn sau khi chuẩn hóa và mỗi mã xuất hiện cùng số lần; ngược lại `False`).
- **Ràng buộc:** Không được sửa `ours` và `carrier`; không dùng `set`, `dict`, `collections`.

### 1.2. Hàm `reconcile_message(ours, carrier)`
- **Input:** `ours`, `carrier` (`list[str]`).
- **Output:** Chuỗi thông báo (`str`) tương ứng từng tình huống:
  - Hai danh sách đều rỗng → `"Chưa có đơn để đối soát."`
  - Số đơn khác nhau (`len(ours) != len(carrier)`) → `"Lệch: số đơn khác nhau (<len(ours)> và <len(carrier)>)."`
  - Khớp toàn bộ `n` đơn → `"Khớp <n> đơn."`
  - Cùng số đơn nhưng có mã không khớp hoặc lệch số lần lặp → `"Lệch: có mã đơn không khớp."`

### 1.3. Phân tích 5 bẫy dữ liệu
1. **Bẫy 1 (Khác thứ tự, khác cách viết):** Chuẩn hóa từng mã bằng `normalize_code` (bỏ khoảng trắng 2 đầu, viết hoa) trên bản sao mới.
2. **Bẫy 2 (Cùng các mã nhưng khác số lần lặp):** Ví dụ `["DH9001", "DH9001", "DH9002"]` và `["DH9001", "DH9002", "DH9002"]` → phải ghép cặp 1–1 (hoặc so từng vị trí sau khi sắp xếp) để trả về `False`.
3. **Bẫy 3 (Khác số đơn):** Kiểm tra `len(ours) != len(carrier)` ngay đầu hàm (`O(1)`) để kết luận lệch ngay lập tức.
4. **Bẫy 4 (Hai bên đều rỗng):** `same_orders_v1([], [])` và `same_orders_v2([], [])` trả `True`; `reconcile_message([], [])` trả `"Chưa có đơn để đối soát."`.
5. **Bẫy 5 (50.000 đơn mỗi bên, dưới 3 giây, giữ nguyên list gốc):** Chọn giải pháp `O(n log n)` và thao tác hoàn toàn trên bản sao mới (`sorted(...)`), không gọi `.sort()` trực tiếp lên list đầu vào.

---

## 2. Đề xuất hai giải pháp

### Giải pháp 1: Duyệt tìm và đánh dấu trên bản sao (`same_orders_v1`)
- **Ý tưởng:** Nếu hai list khác độ dài thì trả `False` ngay. Tạo bản sao đã chuẩn hóa của `carrier` cùng một mảng đánh dấu `used` gồm toàn `False`. Với mỗi mã trong `ours` (sau khi chuẩn hóa), duyệt tuyến tính trong bản sao `carrier` để tìm phần tử đầu tiên chưa được đánh dấu có cùng giá trị; nếu thấy thì đánh dấu `used[i] = True`, nếu không thấy thì trả `False`.
- **Minh họa trên ví dụ mục 1:**
  - `ours = ["DH9001", "DH9002", "DH9003", "DH9004", "DH9005"]`
  - `carrier_norm = ["DH9003", "DH9001", "DH9005", "DH9002", "DH9004"]`, `used = [F, F, F, F, F]`
  - Lần lượt ghép `"DH9001"` (vị trí 1), `"DH9002"` (vị trí 3), `"DH9003"` (vị trí 0), `"DH9004"` (vị trí 4), `"DH9005"` (vị trí 2) → tất cả đều ghép được → `True`.
- **Mã giả:**
```text
HÀM same_orders_v1(ours, carrier):
    NẾU len(ours) != len(carrier): TRẢ VỀ False
    carrier_norm ← [normalize_code(c) với mọi c trong carrier]
    used ← danh sách gồm len(carrier) giá trị False
    VỚI MỖI code TRONG ours:
        target ← normalize_code(code)
        found ← False
        VỚI i TỪ 0 ĐẾN len(carrier_norm) - 1:
            NẾU chưa used[i] VÀ carrier_norm[i] == target:
                used[i] ← True
                found ← True
                THOÁT vòng lặp trong
        NẾU không found: TRẢ VỀ False
    TRẢ VỀ True
```

### Giải pháp 2: Chuẩn hóa và sắp xếp bản sao rồi so sánh (`same_orders_v2`)
- **Ý tưởng:** Kiểm tra độ dài trước; nếu bằng nhau thì tạo hai danh sách mới bằng cách chuẩn hóa và sắp xếp tăng dần bằng `sorted(...)`. Hai danh sách ban đầu có cùng các mã và cùng số lần xuất hiện khi và chỉ khi hai danh sách sau sắp xếp giống hệt nhau từng phần tử một (`ours_sorted == carrier_sorted`).
- **Minh họa trên ví dụ mục 1:**
  - `ours_sorted = ["DH9001", "DH9002", "DH9003", "DH9004", "DH9005"]`
  - `carrier_sorted = ["DH9001", "DH9002", "DH9003", "DH9004", "DH9005"]`
  - Hai danh sách bằng nhau hoàn toàn → trả về `True`.
- **Mã giả:**
```text
HÀM same_orders_v2(ours, carrier):
    NẾU len(ours) != len(carrier): TRẢ VỀ False
    ours_sorted ← sorted([normalize_code(c) với mọi c trong ours])
    carrier_sorted ← sorted([normalize_code(c) với mọi c trong carrier])
    TRẢ VỀ (ours_sorted == carrier_sorted)
```

---

## 3. Đo thời gian thực nghiệm (`timeit`)

- **Môi trường đo:** Python `3.13.15` trên `Windows 11` (chạy trung bình 3 lần bằng `timeit`, dữ liệu khớp nhưng đảo ngược hoàn toàn — trường hợp xấu nhất).

| Số đơn mỗi bên (`n`) | `same_orders_v1` — `O(n²)` | `same_orders_v2` — `O(n log n)` | Nhận xét tỉ lệ khi `n` gấp đôi |
|---:|---:|---:|---|
| 1.000 | 0.01600 giây | 0.00039 giây | `v2` nhanh hơn ~41 lần |
| 2.000 | 0.06416 giây | 0.00033 giây | `v1` tăng **~4,0 lần** (đúng `O(n²)`) |
| 4.000 | 0.25275 giây | 0.00055 giây | `v1` tiếp tục tăng **~3,94 lần**; `v2` vẫn dưới 1 ms |

*(Ước tính tại `n = 50.000`: `v1` sẽ mất khoảng `0.25275 × (50000/4000)² ≈ 39,5 giây`, vượt xa giới hạn 3 giây; trong khi `v2` chỉ mất vài chục mili-giây.)*

---

## 4. Bảng so sánh hai giải pháp và lựa chọn

| Tiêu chí | Giải pháp 1 (`same_orders_v1`) | Giải pháp 2 (`same_orders_v2`) |
|---|---|---|
| **Thời gian (Big-O)** | `O(n²)` | `O(n log n)` |
| **Bộ nhớ phụ (Big-O)** | `O(n)` | `O(n)` |
| **Kết quả đo (`n = 4.000`)** | 0.25275 giây (chậm rõ rệt khi `n` tăng) | 0.00055 giây (rất nhanh) |
| **Độ dễ đọc & bảo trì** | Trung bình (nhiều biến cờ `used`, `found`, 2 vòng lặp lồng) | Rất gọn (chỉ 4 dòng, dễ đọc, ít lỗi) |
| **Phù hợp bối cảnh 50.000 đơn / 3 giây** | Không đạt (ước tính ~40 giây) | Rất phù hợp (chạy trong ~0,03 giây) |

- **Lựa chọn cho `reconcile_message`:** Chọn **Giải pháp 2 (`same_orders_v2`)** vì có độ phức tạp thời gian `O(n log n)` nhanh hơn hàng trăm lần khi `n` lớn, đạt yêu cầu xử lý 50.000 đơn mỗi bên dưới 3 giây, không làm thay đổi 2 list gốc và mã nguồn rất ngắn gọn, dễ bảo trì.

---

## 5. Chạy tay trên Bẫy 2

Đầu vào Bẫy 2:
- `ours = ["DH9001", "DH9001", "DH9002"]`
- `carrier = ["DH9001", "DH9002", "DH9002"]`

### 5.1. Chạy tay Giải pháp 1 (`same_orders_v1`)
1. Kiểm tra độ dài: `len(ours) == 3`, `len(carrier) == 3` → bằng nhau, tiếp tục.
2. Chuẩn hóa bản sao: `carrier_norm = ["DH9001", "DH9002", "DH9002"]`, `used = [False, False, False]`.
3. Xét phần tử 0 của `ours`: `target = "DH9001"`:
   - `i = 0`: `used[0]` là `False` và `carrier_norm[0] == "DH9001"` → khớp! Đánh dấu `used = [True, False, False]`, dừng vòng trong.
4. Xét phần tử 1 của `ours`: `target = "DH9001"`:
   - `i = 0`: `used[0]` là `True` → bỏ qua.
   - `i = 1`: `carrier_norm[1] == "DH9002" != "DH9001"` → bỏ qua.
   - `i = 2`: `carrier_norm[2] == "DH9002" != "DH9001"` → bỏ qua.
   - Hết vòng trong, `found = False` → **hàm trả về `False`**.

### 5.2. Chạy tay Giải pháp 2 (`same_orders_v2`)
1. Kiểm tra độ dài: `3 == 3` → bằng nhau, tiếp tục.
2. Tạo bản sao chuẩn hóa và sắp xếp:
   - `ours_sorted = ["DH9001", "DH9001", "DH9002"]`
   - `carrier_sorted = ["DH9001", "DH9002", "DH9002"]`
3. So sánh từng cặp phần tử từ trái sang phải:
   - Vị trí `0`: `"DH9001" == "DH9001"` → khớp.
   - Vị trí `1`: `"DH9001" != "DH9002"` → lệch ngay lập tức → **hàm trả về `False`**.
