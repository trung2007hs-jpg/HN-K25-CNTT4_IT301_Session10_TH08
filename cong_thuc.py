"""Nghiệp vụ công thức giá khuyến mãi dạng hậu tố trên Haravan.

Công thức viết dạng hậu tố (toán tử đứng sau hai toán hạng, không cần ngoặc), các phần cách nhau bằng khoảng trắng:
số nguyên không âm, biến gia (giá gốc), toán tử + - * / (/ là chia lấy phần nguyên //).
Ví dụ "gia 90 * 100 /" là giảm 10%; "gia 20000 -" là giảm 20.000đ.
"""
import timeit

OPS = ("+", "-", "*", "/")
INVALID = "Biểu thức không hợp lệ"
DIV_ZERO = "Không chia được cho 0"


def to_tokens(text, price):
    """Có sẵn. Tách công thức thành list: số (int) hoặc toán tử (str); gia thay bằng price. Phần lạ hoặc công thức trống báo
    ValueError(INVALID)."""
    parts = text.split()
    if not parts:
        raise ValueError(INVALID)
    tokens = []
    for part in parts:
        if part == "gia":
            tokens.append(price)
        elif part.isdigit():
            tokens.append(int(part))
        elif part in OPS:
            tokens.append(part)
        else:
            raise ValueError(INVALID)
    return tokens


def apply(op, a, b):
    """Có sẵn. a op b; chia cho 0 báo ValueError(DIV_ZERO)."""
    if op == "+":
        return a + b
    if op == "-":
        return a - b
    if op == "*":
        return a * b
    if b == 0:
        raise ValueError(DIV_ZERO)
    return a // b


def eval_v1(text, price):
    """Giải pháp 1. Giá trị công thức với gia = price. Lỗi: ValueError(INVALID) khi phần lạ, thiếu toán hạng, thừa toán hạng;
    ValueError(DIV_ZERO) khi chia cho 0 (xét theo thứ tự tính từ trái sang phải). Không làm đổi gì ngoài biến cục bộ."""
    tokens = to_tokens(text, price)
    work = list(tokens)
    while len(work) > 1:
        operator_index = -1
        for i, token in enumerate(work):
            if token in OPS:
                operator_index = i
                break
        if operator_index == -1:
            raise ValueError(INVALID)
        # Hai toán hạng phải đứng ngay trước toán tử.
        if operator_index < 2:
            raise ValueError(INVALID)
        a = work[operator_index - 2]
        b = work[operator_index - 1]
        op = work[operator_index]
        if not isinstance(a, int) or not isinstance(b, int):
            raise ValueError(INVALID)
        value = apply(op, a, b)
        work = work[:operator_index - 2] + [value] + work[operator_index + 1:]
    if len(work) != 1 or not isinstance(work[0], int):
        raise ValueError(INVALID)
    return work[0]


def eval_v2(text, price):
    """Giải pháp 2: cùng kết quả, cùng lỗi, cách làm khác, nhanh hơn rõ rệt; công thức 200.001 phần trong 1 giây."""
    tokens = to_tokens(text, price)
    stack = []
    for token in tokens:
        if isinstance(token, int):
            stack.append(token)
        else:
            # Toán tử lấy hai toán hạng trên cùng của stack.
            if len(stack) < 2:
                raise ValueError(INVALID)
            b = stack.pop()
            a = stack.pop()
            stack.append(apply(token, a, b))
    if len(stack) != 1:
        raise ValueError(INVALID)
    return stack[0]


class Shop:
    """Có sẵn. Sản phẩm (mã, tên, giá gốc) và công thức đang áp dụng."""

    def __init__(self):
        self.products = [("SP01", "Áo thun", 250000), ("SP02", "Quần jean", 480000), ("SP03", "Mũ lưỡi trai", 120000)]
        self.formula = "gia"


def money(value):
    """Có sẵn. 225000 -> "225.000đ"."""
    return ("-" if value < 0 else "") + f"{abs(value):,}".replace(",", ".") + "đ"


def set_formula(shop, text):
    """Đổi công thức (bỏ khoảng trắng thừa): phải tính được (eval_v2) cho mọi sản phẩm và không ra giá âm, không thì báo lỗi của
    eval_v2 hoặc ValueError("Giá sau khuyến mãi của <mã> bị âm") (sản phẩm đầu tiên bị âm) và giữ công thức cũ. Trả về công thức."""
    if not isinstance(text, str):
        raise ValueError(INVALID)
    formula = " ".join(text.split())
    if not formula:
        raise ValueError(INVALID)
    old_formula = shop.formula
    try:
        for code, name, price in shop.products:
            value = eval_v2(formula, price)
            if value < 0:
                raise ValueError("Giá sau khuyến mãi của %s bị âm" % code)
    except ValueError:
        shop.formula = old_formula
        raise
    shop.formula = formula
    return formula


def promo_prices(shop):
    """List (mã, tên, giá gốc, giá khuyến mãi) theo công thức hiện tại."""
    result = []
    for code, name, price in shop.products:
        promo_price = eval_v2(shop.formula, price)
        result.append((code, name, price, promo_price))
    return result


def benchmark(sizes):
    """Với từng n: công thức "gia" + n lần " 1 +"; đo (ms) eval_v1 và eval_v2 với giá 100. Trả về list bộ (n, ms 1, ms 2)."""
    result = []
    for n in sizes:
        formula = "gia" + " 1 +" * n
        time_v1 = timeit.timeit(lambda: eval_v1(formula, 100), number=1) * 1000
        time_v2 = timeit.timeit(lambda: eval_v2(formula, 100), number=1) * 1000
        result.append((n, time_v1, time_v2))
    return result
