"""Xếp sản phẩm theo giá ở Điện Máy Xanh bằng ba thuật toán, đếm phép so sánh và đo thời gian."""
import random
import timeit

ALGORITHMS = ["selection", "bubble", "insertion"]


def make_products():
    """Có sẵn. Dữ liệu mẫu: list [mã, tên, giá (nghìn đồng)] theo thứ tự nhập."""
    return [["DMX104", "Nồi cơm điện", 1290], ["DMX101", "Quạt đứng", 690], ["DMX107", "Máy xay sinh tố", 890],
            ["DMX102", "Bàn ủi hơi nước", 690], ["DMX110", "Lò vi sóng", 2190]]


def add_product(products, code, name, price_text):
    """Thêm sản phẩm; mã DMX + 3 chữ số, không trùng; giá nguyên từ 10 đến 100000; trả mã."""
    clean_code = code.strip().upper()
    if (
        len(clean_code) != 6
        or clean_code[:3] != "DMX"
        or not (clean_code[3:].isascii() and clean_code[3:].isdigit())
    ):
        raise ValueError("Mã phải có dạng DMX và 3 chữ số")

    for item in products:
        if item[0].upper() == clean_code:
            raise ValueError(f"Mã đã có: {clean_code}")

    clean_name = name.strip()
    if not clean_name:
        raise ValueError("Tên sản phẩm không được để trống")

    clean_price = price_text.strip()
    if not (clean_price.isascii() and clean_price.isdigit()):
        raise ValueError("Giá phải là số nguyên từ 10 đến 100000")
    price = int(clean_price)
    if price < 10 or price > 100000:
        raise ValueError("Giá phải là số nguyên từ 10 đến 100000")

    products.append([clean_code, clean_name, price])
    return clean_code


def comes_before(a, b):
    """True nếu sản phẩm a đứng trước sản phẩm b (giá tăng dần, cùng giá thì mã nhỏ hơn trước)."""
    if a[2] != b[2]:
        return a[2] < b[2]
    return a[0] < b[0]


def selection_sort(items):
    """Sắp xếp chọn tại chỗ, trả về số phép so sánh hai sản phẩm."""
    n = len(items)
    comparisons = 0
    for i in range(n - 1):
        min_idx = i
        for j in range(i + 1, n):
            comparisons += 1
            if comes_before(items[j], items[min_idx]):
                min_idx = j
        if min_idx != i:
            temp = items[i]
            items[i] = items[min_idx]
            items[min_idx] = temp
    return comparisons


def bubble_sort(items):
    """Sắp xếp nổi bọt có cờ dừng sớm tại chỗ, trả về số phép so sánh hai sản phẩm."""
    n = len(items)
    comparisons = 0
    for i in range(n - 1):
        swapped = False
        for j in range(n - 1 - i):
            comparisons += 1
            if comes_before(items[j + 1], items[j]):
                temp = items[j]
                items[j] = items[j + 1]
                items[j + 1] = temp
                swapped = True
        if not swapped:
            break
    return comparisons


def insertion_sort(items):
    """Sắp xếp chèn tại chỗ, trả về số phép so sánh hai sản phẩm (kể cả lần so làm vòng dừng)."""
    n = len(items)
    comparisons = 0
    for i in range(1, n):
        current = items[i]
        j = i - 1
        while j >= 0:
            comparisons += 1
            if comes_before(current, items[j]):
                items[j + 1] = items[j]
                j -= 1
            else:
                break
        items[j + 1] = current
    return comparisons


def sort_products(products, algorithm):
    """(list MỚI xếp giá tăng dần, số phép so sánh hai sản phẩm) theo thuật toán đã chọn; không sửa products."""
    if algorithm not in ALGORITHMS:
        raise ValueError("Thuật toán phải là selection, bubble hoặc insertion")

    # Tạo bản chép để không làm đổi danh sách gốc
    items = [item[:] for item in products]
    if algorithm == "selection":
        comparisons = selection_sort(items)
    elif algorithm == "bubble":
        comparisons = bubble_sort(items)
    else:
        comparisons = insertion_sort(items)
    return (items, comparisons)


def bench(sizes):
    """Mỗi n trong sizes một dòng (n, ms selection, ms bubble, ms insertion): xếp n sản phẩm ngẫu nhiên (hạt giống 5), mỗi cách 1 lần."""
    results = []
    for n in sizes:
        rng = random.Random(5)
        # Dựng dữ liệu ngẫu nhiên trước khi bấm giờ
        data = [[f"DMX{i:03d}", f"SP {i}", rng.randint(10, 100000)] for i in range(n)]
        times = []
        for alg in ALGORITHMS:
            ms = timeit.timeit(lambda: sort_products(data, alg), number=1) * 1000
            times.append(ms)
        results.append((n, times[0], times[1], times[2]))
    return results
