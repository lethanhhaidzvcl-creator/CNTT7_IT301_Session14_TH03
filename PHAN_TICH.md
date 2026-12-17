# Phân tích và thiết kế: đơn thuốc An Khang

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra / trả về khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| Tạo đơn (`add_order` / Chức năng 1) | `phone_text` (`str`), `items_text` (`str`) | Trả về mã đơn `DTxxxx` (`str`); CLI in `Đã tạo đơn DTxxxx.` | `Số điện thoại phải gồm 10 chữ số, bắt đầu bằng 0`; `Dòng thuốc sai dạng: <phần sai>`; `Thuốc lặp trong đơn: <MÃ>`; mã đơn không tăng khi lỗi |
| Tra cứu danh sách đơn (`orders_of` / Chức năng 2.1) | `phone_text` (`str`) | Trả về `list[str]` mã đơn theo thứ tự tạo; CLI in `Các đơn: <ds mã>` | `Số điện thoại phải gồm 10 chữ số, bắt đầu bằng 0`; `Khách <số> chưa có đơn` |
| Thuốc mua nhiều nhất (`top_medicine` / Chức năng 2.2) | `phone_text` (`str`) | Trả về `(mã_thuốc, tổng_số_lượng)`; CLI in `Mua nhiều nhất: <MÃ> (<SL>)` | `Số điện thoại phải gồm 10 chữ số, bắt đầu bằng 0`; `Khách <số> chưa có đơn` |
| Hủy đơn (`cancel_order` / Chức năng 3) | `order_text` (`str`) | Trả về số điện thoại (`str`) của đơn đã hủy | `Không có đơn <MÃ>` |
| Thoát (`main` / Chức năng 4) | Phím `4` (`str`) | In `Đang lưu <số đơn> đơn. Tạm biệt!` và thoát vòng lặp | Lựa chọn menu sai: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.` |

## 2. Luồng chương trình

1. Khởi tạo sổ đơn mẫu `book = make_book()` gồm 3 đơn (`DT0001`, `DT0002`, `DT0003`) của `0912345678` và `0987654321`[cite: 2].
2. Vòng lặp menu chính (`main.py`):
   - In menu chính và đọc lựa chọn (`1`–`4`).
   - **Chọn `1` (Tạo đơn)**: nhập số điện thoại và chuỗi thuốc; gọi `add_order(book, phone, items)`. Nếu hợp lệ thì cấp mã `DTxxxx`, tăng `book["next"]`, lưu vào `book["orders"]` và `book["by_phone"]`; nếu lỗi thì bắt `ValueError` và in `Lỗi: <thông báo>`.
   - **Chọn `2` (Tra cứu theo khách)**: nhập số điện thoại; kiểm tra/lấy danh sách đơn của khách (`orders_of`). Nếu lỗi thì in `Lỗi: <thông báo>`. Nếu có đơn, mở menu phụ (`1`: Danh sách đơn, `2`: Thuốc mua nhiều nhất, `3`: Hủy đơn của khách) và thực thi tương ứng.
   - **Chọn `3` (Hủy đơn)**: nhập mã đơn; gọi `cancel_order(book, order_id)`. Nếu hợp lệ thì xóa khỏi `book["orders"]` và `book["by_phone"]` (xóa luôn key số điện thoại nếu danh sách rỗng); nếu lỗi thì in `Lỗi: <thông báo>`.
   - **Chọn `4` (Thoát)**: in thông báo tạm biệt và kết thúc chương trình.
   - **Chọn khác `1`–`4`**: in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.` và tiếp tục vòng lặp.

## 3. Hai dict sau từng thao tác

Khởi tạo `make_book()`[cite: 2]:
- `orders`: `DT0001` (`0912345678`: `[("PARA", 2)]`), `DT0002` (`0987654321`: `[("AMOX", 1)]`), `DT0003` (`0912345678`: `[("VITC", 3)]`), `next = 4`.
- `by_phone`: `{"0912345678": ["DT0001", "DT0003"], "0987654321": ["DT0002"]}`.

| Thao tác | `orders` (tóm tắt khóa & đơn) | `by_phone` |
|---|---|---|
| Sau `make_book()` | `DT0001`, `DT0002`, `DT0003` (`next = 4`) | `0912345678`: `["DT0001", "DT0003"]`<br>`0987654321`: `["DT0002"]` |
| Tra `0912345678` (1 & 2) | Không đổi (`DT0001`..`DT0003`, `next = 4`) | Không đổi |
| Tạo đơn lỗi lặp `PARA` (`0987654321`) | Không đổi (`next` vẫn là `4`) | Không đổi |
| Tạo đơn lỗi dạng `AMOX 2` (`0987654321`) | Không đổi (`next` vẫn là `4`) | Không đổi |
| Tạo đơn hợp lệ `0987 654 321` (`AMOX x2`) | Thêm `DT0004` (`0987654321`: `[("AMOX", 2)]`), `next = 5` | `0912345678`: `["DT0001", "DT0003"]`<br>`0987654321`: `["DT0002", "DT0004"]` |
| Tra `0900000000` (chưa có đơn) | Không đổi | Không đổi |
| Hủy đơn của `0912345678` (`DT0001`, `DT0003`) | Xóa `DT0001`, `DT0003`; còn `DT0002`, `DT0004` | `0912345678` bị xóa khỏi `by_phone`; còn `0987654321`: `["DT0002", "DT0004"]` |
| Hủy `dt0001` và `DT0009` (lỗi) | Không đổi | Không đổi |

## 4. Thời điểm tạo mã đơn; Big-O tra theo khách

- **Vì sao tạo mã đơn sau khi kiểm tra xong dữ liệu**: Nếu cấp mã `DTxxxx` và tăng `book["next"]` trước khi kiểm tra số điện thoại hoặc danh sách thuốc, khi đơn bị từ chối do lỗi thì mã đơn đã bị tiêu hao, gây nhảy mã (`DT0004` bị bỏ qua) và vi phạm quy tắc mã đơn liên tục. Kiểm tra hoàn tất trước mới cấp mã giúp `next` chỉ tăng khi đơn thực sự được tạo.
- **Độ phức tạp Big-O**:
  - **Duyệt toàn bộ `list` đơn**: Với $N$ đơn trên toàn chuỗi, mỗi lần tra phải duyệt qua tất cả $N$ phần tử nên tốn $O(N)$ cho mỗi lượt tra; với $Q$ lượt tra tốn $O(Q \cdot N)$ (với $N = 30.000, Q = 3.000$ sẽ lên tới $\sim 9 \times 10^7$ bước).
  - **Tra qua `dict` `by_phone` kết hợp `list` mã đơn của khách**: Tra cứu khóa số điện thoại trên `dict` trung bình mất $O(1)$, sau đó chỉ duyệt trên danh sách $k$ đơn của riêng khách đó ($k \ll N$, trung bình $30.000 / 3.000 = 10$ đơn), nên chi phí tra danh sách đơn chỉ là $O(1)$ (hoặc $O(k)$ khi tính thuốc mua nhiều nhất), nhanh hơn rất nhiều và đạt yêu cầu dưới 3 giây.