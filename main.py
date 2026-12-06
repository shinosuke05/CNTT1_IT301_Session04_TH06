"""Chương trình menu dòng lệnh xếp pallet kho Vinamilk. Chạy: python main.py"""
from xep_pallet import benchmark, count_calls, layouts, parse_length, ways

SIZES = (20, 24, 28)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== VINAMILK BÌNH DƯƠNG - XẾP PALLET =====")
    print("1. Số cách xếp một dãy kệ")
    print("2. Số lời gọi của bản không nhớ")
    print("3. Liệt kê các cách xếp")
    print("4. Đo bản không nhớ và bản lru_cache")
    print("5. Thoát")


def _print_benchmark_rows(rows):
    """In bảng kết quả đo thời gian của chức năng 4."""
    print("n | không nhớ (ms) | lru_cache (ms)")
    for n, naive_ms, cached_ms in rows:
        print(f"{n} | {naive_ms:.3f} | {cached_ms:.3f}")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            raw_length = input("Chiều dài dãy kệ (m): ")
            try:
                length = parse_length(raw_length, 1000)
                total_ways, method = ways(length)
                digits_count = len(str(total_ways))
                if digits_count > 30:
                    print(f"Dãy {length} m có số có {digits_count} chữ số cách xếp (tính bằng {method}).")
                else:
                    print(f"Dãy {length} m có {total_ways} cách xếp (tính bằng {method}).")
            except ValueError as error:
                print(f"Lỗi: {error}")

        elif choice == "2":
            raw_length = input("Chiều dài dãy kệ (m): ")
            try:
                length = parse_length(raw_length, 30)
                calls = count_calls(length)
                print(f"Bản không nhớ gọi hàm {calls} lần với n = {length}.")
            except ValueError as error:
                print(f"Lỗi: {error}")

        elif choice == "3":
            raw_length = input("Chiều dài dãy kệ (m): ")
            try:
                length = parse_length(raw_length, 8)
                all_layouts = layouts(length)
                print(f"{len(all_layouts)} cách: {', '.join(all_layouts)}")
            except ValueError as error:
                print(f"Lỗi: {error}")

        elif choice == "4":
            rows = benchmark(SIZES)
            _print_benchmark_rows(rows)

        elif choice == "5":
            print("Đã lưu phương án xếp kho. Tạm biệt!")
            break

        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
    