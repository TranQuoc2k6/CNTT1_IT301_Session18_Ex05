# Phân tích và thiết kế: xếp sản phẩm Điện Máy Xanh

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem sản phẩm theo giá | Menu phụ (`1`, `2`, `3`) | Từng dòng `<mã> \| <tên> \| <giá> nghìn` và `Số phép so sánh: <k>` | - Cùng giá: mã nhỏ hơn trước<br>- Menu phụ sai: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 3.`<br>- Không sửa danh sách gốc |
| 2. Thêm sản phẩm | `code`, `name`, `price_text` (`str`) | `Đã thêm <MÃ>` | - Mã sai dạng: `Lỗi: Mã phải có dạng DMX và 3 chữ số`<br>- Mã trùng: `Lỗi: Mã đã có: <MÃ>`<br>- Tên trống: `Lỗi: Tên sản phẩm không được để trống`<br>- Giá sai: `Lỗi: Giá phải là số nguyên từ 10 đến 100000` |
| 3. Đo thời gian | Không cần nhập | Bảng `n \| selection (ms) \| bubble (ms) \| insertion (ms)` với `500, 1000, 2000` | Dựng dữ liệu ngẫu nhiên trước khi bấm giờ; mỗi thuật toán xếp bản chép |
| Menu chính (`4` thoát) | `choice: str` (`1`–`4`) | Chức năng tương ứng; `4` in `Tạm biệt!` | Ngoài `1`–`4`: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.` |

## 2. Luồng chương trình (cả menu phụ)

1. Khởi tạo `products = make_products()` (5 sản phẩm mẫu).
2. Lặp vô hạn: gọi `show_menu()` và đọc `choice`.
3. Rẽ nhánh:
   - `1`: vào `view_menu(products)` → in menu phụ (`1. Selection sort`, `2. Bubble sort`, `3. Insertion sort`), đọc `pick`.
     - Hợp lệ (`1..3`) → gọi `sort_products(products, alg)`, in danh sách và `Số phép so sánh: <k>`.
     - Sai → in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 3.`.
   - `2`: nhập mã, tên, giá và gọi `add_product(...)` trong `try/except ValueError`.
   - `3`: gọi `bench((500, 1000, 2000))` và in bảng thời gian.
   - `4`: in `Tạm biệt!` và dừng.
   - Khác `1`–`4`: in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.`.

## 3. Chạy tay ba thuật toán trên 5 sản phẩm

Dữ liệu ban đầu: `[DMX104(1290), DMX101(690), DMX107(890), DMX102(690), DMX110(2190)]`.

### Selection sort (`10` phép so sánh)
| Vòng `i` | List sau vòng | Số phép so sánh tích lũy |
|---|---|---|
| `i = 0` | `[DMX101, DMX104, DMX107, DMX102, DMX110]` | `4` |
| `i = 1` | `[DMX101, DMX102, DMX107, DMX104, DMX110]` | `7` (`4 + 3`) |
| `i = 2` | `[DMX101, DMX102, DMX107, DMX104, DMX110]` | `9` (`7 + 2`) |
| `i = 3` | `[DMX101, DMX102, DMX107, DMX104, DMX110]` | **`10`** (`9 + 1`) |

### Bubble sort có cờ (`9` phép so sánh)
| Lượt | List sau lượt | `swapped` | Số phép so sánh tích lũy |
|---|---|---|---|
| 1 | `[DMX101, DMX107, DMX102, DMX104, DMX110]` | `True` | `4` |
| 2 | `[DMX101, DMX102, DMX107, DMX104, DMX110]` | `True` | `7` (`4 + 3`) |
| 3 | `[DMX101, DMX102, DMX107, DMX104, DMX110]` | `False` → dừng | **`9`** (`7 + 2`) |

### Insertion sort (`7` phép so sánh)
| Vòng `i` | Phần tử chèn | List sau vòng | Số phép so sánh tích lũy |
|---|---|---|---|
| `i = 1` | `DMX101(690)` | `[DMX101, DMX104, DMX107, DMX102, DMX110]` | `1` (so với `104`, dời) |
| `i = 2` | `DMX107(890)` | `[DMX101, DMX107, DMX104, DMX102, DMX110]` | `3` (so `104` dời, so `101` dừng) |
| `i = 3` | `DMX102(690)` | `[DMX101, DMX102, DMX107, DMX104, DMX110]` | `6` (so `104`, `107` dời, so `101` dừng) |
| `i = 4` | `DMX110(2190)` | `[DMX101, DMX102, DMX107, DMX104, DMX110]` | **`7`** (so `104` dừng) |

*(Kết quả đúng thứ tự trên màn hình in từ `sort_products` là `[DMX101, DMX102, DMX107, DMX104, DMX110]` với số phép so sánh lần lượt **`10 / 9 / 7`**).*

## 4. Bảng số đo trên máy của bạn

| n | selection (ms) | bubble (ms) | insertion (ms) |
|---|---|---|---|
| 500 | 8.0 | 11.4 | 5.1 |
| 1000 | 31.7 (`x4.0`) | 46.8 (`x4.1`) | 21.9 (`x4.3`) |
| 2000 | 127.2 (`x4.0`) | 190.7 (`x4.1`) | 85.8 (`x3.9`) |

Phiên bản Python, máy đo: Python 3.14.5, Apple M1 (macOS 26.7.2), `random.Random(5)`.

## 5. Nhận xét

- Khi `n` tăng gấp đôi (`500 → 1000 → 2000`), thời gian của cả ba thuật toán đều tăng xấp xỉ **4 lần** (`3.9x – 4.3x`), khớp với độ phức tạp **`O(n²)`** trên dữ liệu ngẫu nhiên. Trong ba thuật toán, **Insertion sort** chạy nhanh nhất (ít hơn khoảng 1.5 lần Selection và hơn 2 lần Bubble).
- **Vì sao số phép so sánh là thước đo tốt hơn thời gian để so thuật toán:** Thời gian chạy (`ms`) phụ thuộc tốc độ CPU, phiên bản Python, tiến trình chạy nền và cơ chế bộ nhớ đệm nên có thể dao động giữa các lần đo hoặc máy khác nhau. Số phép so sánh chỉ phụ thuộc vào **thuật toán và dữ liệu đầu vào**, luôn ổn định và tái lập chính xác trên mọi máy.
