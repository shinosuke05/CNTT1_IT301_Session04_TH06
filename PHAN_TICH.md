# Phân tích và thiết kế: xếp pallet Vinamilk

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Số cách xếp một dãy kệ (1–1.000 m) | n: str -> int (1..1000) | Dãy <n> m có <số cách> cách xếp (tính bằng <lru_cache / vòng lặp>). (nếu len(str(ways)) > 30: Dãy <n> m có số có <k> chữ số cách xếp (tính bằng <phương thức>).) | Bẫy 1 (1 -> 1, 2 -> 2); Bẫy 2 (1000 -> 209 chữ số, dùng vòng lặp); Bẫy 3 (sai/ngoài 1..1000): Lỗi: Chiều dài phải là số nguyên từ 1 đến 1000 mét. |
| 2. Số lời gọi của bản không nhớ (1–30 m) | n: str -> int (1..30) | Bản không nhớ gọi hàm <số lời gọi> lần với n = <n>. | Bẫy 1 (1 -> 1, 2 -> 1); Bẫy 3 (sai/ngoài 1..30): Lỗi: Chiều dài phải là số nguyên từ 1 đến 30 mét. |
| 3. Liệt kê các cách xếp (1–8 m) | n: str -> int (1..8) | <m> cách: <cách 1>, <cách 2>, ... (ví dụ n = 4: 5 cách: 1+1+1+1, 1+1+2, 1+2+1, 2+1+1, 2+2) | Bẫy 3 (sai/ngoài 1..8): Lỗi: Chiều dài phải là số nguyên từ 1 đến 8 mét; Bẫy 4 (8 -> 34 cách không trùng). |
| 4. Đo bản không nhớ và bản lru_cache | Lựa chọn '4' (str), SIZES = (20, 24, 28) | Bảng n \| không nhớ (ms) \| lru_cache (ms) kèm 3 dòng 20, 24, 28 | Đo lần lượt ways_naive và ways_cached (xóa cache trước mỗi lần), không dừng khi gặp lỗi nhập menu. |
| 5. Thoát | Lựa chọn '5' (str) | Đã lưu phương án xếp kho. Tạm biệt! | Bẫy 5 (chọn menu chính sai): Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.. |

## 2. Luồng chương trình
- main() lặp vô hạn in menu chính (1–5) qua show_menu() và đọc lựa chọn (input("Chọn chức năng (1-5): ").strip()):
  - '1': gọi parse_length(raw, 1000) -> value, method = ways(n) -> nếu len(str(value)) > 30 in số chữ số, ngược lại in giá trị value cùng phương thức (lru_cache hoặc vòng lặp).
  - '2': gọi parse_length(raw, 30) -> calls = count_calls(n) -> in Bản không nhớ gọi hàm <calls> lần với n = <n>..
  - '3': gọi parse_length(raw, 8) -> items = layouts(n) -> in <len(items)> cách: <", ".join(items)>.
  - '4': gọi benchmark(SIZES) -> in header n | không nhớ (ms) | lru_cache (ms) và từng dòng kết quả.
  - '5': in Đã lưu phương án xếp kho. Tạm biệt! rồi thoát vòng lặp.
  - Khác '1'–'5': in Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5..
  - Khi parse_length báo ValueError: in Lỗi: <error> và quay lại menu chính.
## 3. Cây lời gọi và số lời gọi

Cây lời gọi ways_naive(5):
text
ways_naive(5)
├── ways_naive(4)
│   ├── ways_naive(3)
│   │   ├── ways_naive(2) -> 2
│   │   └── ways_naive(1) -> 1
│   └── ways_naive(2) -> 2   [lặp lại]
└── ways_naive(3)           [lặp lại]
    ├── ways_naive(2) -> 2  [lặp lại]
    └── ways_naive(1) -> 1  [lặp lại]

| n | Số lời gọi |
|---|---|
| 10 | 177 |
| 20 | 21891 |
| 25 | 150049 |
| 30 | 1664079 |

## 4. lru_cache, vòng lặp và số đo

Phiên bản Python, máy đo:
- Vì sao lru_cache nhanh hơn: Mỗi giá trị n chỉ được tính đúng 1 lần rồi lưu vào bộ nhớ đệm; các lần gọi lại với cùng tham số n sẽ trả về ngay trong $O(1)$ mà không tách nhánh đệ quy nữa, đưa độ phức tạp thời gian từ hàm mũ $O(\varphi^n)$ về tuyến tính $O(n)$.
- Vì sao vẫn gặp RecursionError khi n lớn: ways_cached(n) vẫn đi xuống bằng đệ quy tới các trường hợp cơ sở (n = 1, n = 2), nên chiều sâu call stack tối đa lên tới khoảng n khung gọi. Khi n lớn (như n = 1000 trên cấu hình mặc định), độ sâu vượt giới hạn đệ quy (sys.getrecursionlimit(), thường là 1000). Vì vậy với n > CACHED_SAFE (n > 400), hàm ways(n) chuyển sang ways_loop(n) (vòng lặp) để có độ sâu stack $O(1)$ và chạy nhanh trong < 2 giây.

| n | Không nhớ (ms) | lru_cache (ms) |
|---|---|---|
| 20 | ~0.4 | ~0.004 |
| 24 | ~2.5 | ~0.004 |
| 28 | ~17.0 | ~0.005 |
