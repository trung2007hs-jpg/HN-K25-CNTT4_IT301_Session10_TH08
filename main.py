"""Chương trình menu dòng lệnh công thức khuyến mãi Haravan. Chạy: python main.py"""
from cong_thuc import Shop, money, eval_v1, eval_v2, set_formula, promo_prices, benchmark

SIZES = (1000, 2000, 4000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== HARAVAN - CÔNG THỨC KHUYẾN MÃI =====")
    print("1. Xem giá khuyến mãi")
    print("2. Đổi công thức")
    print("3. Thử công thức với một giá")
    print("4. Đo so sánh hai giải pháp")
    print("5. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    shop = Shop()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()
        match choice:
            case "1":
                print("Công thức: %s" % shop.formula)
                for code, name, price, promo_price in promo_prices(shop):
                    print("%s | %s | %s -> %s" % (
                        code,
                        name,
                        money(price),
                        money(promo_price),
                    ))

            case "2":
                formula = input("Công thức: ")
                try:
                    formula = set_formula(shop, formula)
                    print("Đã áp dụng: %s" % formula)
                except ValueError as error:
                    print("Lỗi: %s" % error)

            case "3":
                print("1. Giải pháp 1")
                print("2. Giải pháp 2")
                method = input("Chọn giải pháp (1-2): ").strip()
                if method not in ("1", "2"):
                    print("Lựa chọn không hợp lệ.")
                    continue

                formula = input("Công thức: ")
                price_text = input("Giá gốc: ")
                try:
                    price = int(price_text)
                    if price < 0:
                        raise ValueError("Giá gốc phải là số nguyên không âm")
                    if method == "1":
                        result = eval_v1(formula, price)
                    else:
                        result = eval_v2(formula, price)
                    print("Kết quả: %s" % money(result))
                except (TypeError, ValueError) as error:
                    if isinstance(error, ValueError) and str(error) in (
                        "Biểu thức không hợp lệ",
                        "Không chia được cho 0",
                        "Giá gốc phải là số nguyên không âm",
                    ):
                        print("Lỗi: %s" % error)
                    else:
                        print("Lỗi: Giá gốc phải là số nguyên không âm")

            case "4":
                print("n | giải pháp 1 (ms) | giải pháp 2 (ms)")
                for n, time_v1, time_v2 in benchmark(SIZES):
                    print("%d | %.1f | %.1f" % (n, time_v1, time_v2))

            case "5":
                print("Đã lưu công thức. Tạm biệt!")
                return
    
            case _:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
