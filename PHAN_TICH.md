# Phân tích và thiết kế: lọc sản phẩm theo giá Nguyễn Kim

## 1. Input / Output

Chức năng 1 — Xem danh mục: Không cần nhập thêm dữ liệu. Chương trình in danh sách sản phẩm và tổng số. Nếu danh mục rỗng, in `Có 0 sản phẩm`.

Chức năng 2 — Lọc theo giá:

- Trong khoảng: Nhập giá từ và giá đến; in các sản phẩm có giá nằm trong khoảng bao gồm cả hai đầu và tổng số sản phẩm. Nếu giá từ lớn hơn giá đến, báo lỗi khoảng giá. Nếu khoảng hợp lệ nhưng không có sản phẩm, in `Có 0 sản phẩm`.
- Dưới mức: Nhập một mức giá; in các sản phẩm có giá nhỏ hơn mức đó và tổng số. Nếu không có sản phẩm thỏa mãn, in `Có 0 sản phẩm`.
- Từ mức trở lên: Nhập một mức giá; in các sản phẩm có giá lớn hơn hoặc bằng mức đó và tổng số. Nếu không có sản phẩm thỏa mãn, in `Có 0 sản phẩm`.
- Quay lại: Chọn `4` để trở về menu chính. Lựa chọn khác `1` đến `4` báo lỗi rồi trở về menu chính.

Chức năng 3 — Gợi ý ngân sách: Nhập ngân sách; chương trình in hai dòng gồm sản phẩm đắt nhất không vượt ngân sách và sản phẩm rẻ nhất vượt ngân sách. Nếu không có sản phẩm phù hợp ở một phía, phía đó in `không có`. Danh mục rỗng thì cả hai đều không có.

Chức năng 4 — Thêm sản phẩm: Nhập giá, mã sản phẩm dạng `NK` kèm 4 chữ số và tên dài từ 1 đến 40 ký tự. Nếu dữ liệu hợp lệ, thêm sản phẩm đúng vị trí và in vị trí bắt đầu từ 1. Nếu giá hoặc mã sai, mã đã tồn tại, hoặc tên không hợp lệ, báo lỗi và không thêm sản phẩm.

Chức năng 5 — Thoát: Chọn `5` để in số sản phẩm hiện có và kết thúc chương trình. Lựa chọn chính khác `1` đến `5` báo lỗi rồi hiện lại menu.

Các thông báo kiểm tra dữ liệu được in sau `Lỗi:`:

| Điều kiện               | Thông báo                                  |
|-------------------------|--------------------------------------------|
| Giá không hợp lệ        | `Giá phải là số nguyên từ 0 đến 200000000` |
| Khoảng giá bị đảo       | `Khoảng giá không hợp lệ: <từ> - <đến>`    |
| Chọn sai cách lọc       | `Lựa chọn lọc phải từ 1 đến 4`             |
| Mã không đúng định dạng | `Mã sản phẩm phải có dạng NK và 4 chữ số`  |
| Mã đã tồn tại           | `Mã sản phẩm đã có: <mã>`                  |
| Tên rỗng hoặc quá dài   | `Tên sản phẩm phải có từ 1 đến 40 ký tự`   |

Giá được đọc bằng `check_price`: số nguyên từ 0 đến 200.000.000, có thể có dấu chấm phân cách hàng nghìn. Với danh mục mẫu, khoảng 3.990.000–8.990.000 trả về 5 sản phẩm, gồm đủ các sản phẩm bằng cả hai đầu. Thêm `NK1009` giá 3.990.000 đặt sau `NK1002` và `NK1005`. Ngân sách dưới giá nhỏ nhất không có gợi ý vừa túi tiền; ngân sách cao hơn mọi giá không có sản phẩm vượt ngân sách.

## 2. Luồng chương trình

1. Khởi tạo danh mục bằng `make_catalog()` và tập mã từ danh mục.
2. In menu chính, đọc lựa chọn và thực hiện chức năng tương ứng. Lỗi nhập liệu được in sau `Lỗi:`; chương trình không kết thúc vì lỗi.
3. Khi lọc, in menu phụ. Lựa chọn `1`, `2`, `3` lần lượt đọc khoảng giá, giá trần, hoặc giá sàn; lựa chọn `4` quay lại. Sau khi lọc hoặc báo lỗi, trở về menu chính.
4. Khi gợi ý, tìm ranh giới lớn hơn ngân sách một đơn vị. Phần tử trước ranh giới là sản phẩm vừa túi tiền nhất; phần tử tại ranh giới là sản phẩm rẻ nhất vượt ngân sách.
5. Khi thêm, kiểm tra giá, chuẩn hóa và kiểm tra mã, kiểm tra tên; chỉ sau khi mọi dữ liệu hợp lệ mới chèn sản phẩm và cập nhật tập mã.
6. Lựa chọn `5` in số sản phẩm và kết thúc.

## 3. Mốc tìm cho bisect

Danh mục được sắp tăng dần theo bộ `(giá, mã, tên)`. Các hàm lọc dùng `bisect_left` với khóa dạng `(giá,)`. Khi hai tuple có cùng phần tử đầu, tuple ngắn `(giá,)` đứng trước tuple sản phẩm `(giá, mã, tên)`: phần tử của khóa đã hết trước khi tuple dài có phần tử khác, nên mốc tìm nằm trước mọi sản phẩm có giá đúng bằng khóa.

Các vị trí dưới đây là chỉ số chèn 0-based trên danh mục mẫu có 8 sản phẩm:

| Mốc tìm                            | Vị trí | Ý nghĩa                          |
|------------------------------------|--------|----------------------------------|
| `bisect_left(catalog, (3990000,))` | 1      | Trước hai sản phẩm giá 3.990.000 |
| `bisect_left(catalog, (4000000,))` | 3      | Sau nhóm giá 3.990.000           |
| `bisect_left(catalog, (8990000,))` | 4      | Trước hai sản phẩm giá 8.990.000 |
| `bisect_left(catalog, (9000000,))` | 6      | Sau nhóm giá 8.990.000           |

- Trong khoảng `[low, high]`: lấy lát cắt từ `bisect_left(catalog, (low,))` đến `bisect_left(catalog, (high + 1,))`.
- Dưới mức `price`: lấy `catalog[:bisect_left(catalog, (price,))]`.
- Từ mức `price` trở lên: lấy `catalog[bisect_left(catalog, (price,)):]`.
- Gợi ý: `boundary = bisect_left(catalog, (budget + 1,))`; ứng viên vừa túi tiền ở `boundary - 1` (nếu có), ứng viên vượt ngân sách ở `boundary` (nếu có).
- Thêm: tìm vị trí bằng `bisect_left(catalog, (price, code))`, để mã mới đứng đúng thứ tự trong nhóm cùng giá.

## 4. Vì sao dùng giá đến + 1

Giá là số nguyên. Mọi giá hợp lệ không vượt quá `high` đều nhỏ hơn `high + 1`, nên `bisect_left(catalog, (high + 1,))` đứng sau toàn bộ sản phẩm giá `high` và trước sản phẩm có giá lớn hơn `high`. Do đó lát cắt chứa đủ sản phẩm ở cả hai đầu khoảng.

Không dùng `bisect_right(catalog, (high,))`: khóa `(high,)` ngắn hơn mọi tuple sản phẩm có giá `high`, nên nó đứng trước nhóm sản phẩm đó. `bisect_right` chỉ đi qua phần tử bằng chính khóa tìm kiếm; danh mục không có tuple một phần tử như vậy. Kết quả vì thế vẫn nằm trước nhóm giá `high`, làm mất các sản phẩm bằng giá đến. Dùng `high + 1` với `bisect_left` loại bỏ sự mơ hồ này.

## 5. Big-O

Với `n` sản phẩm và `k` sản phẩm được trả về:

| Thao tác                    | Thời gian    | Bộ nhớ phụ / kết quả |
|-----------------------------|--------------|----------------------|
| Mỗi lần tìm mốc bằng bisect | O(log n)     | O(1)                 |
| Lọc và tạo lát cắt kết quả  | O(log n + k) | O(k)                 |
| Gợi ý hai sản phẩm          | O(log n)     | O(1)                 |
| Thêm sản phẩm vào list      | O(n)         | O(1) ngoài list      |

Chèn dùng O(log n) để tìm vị trí nhưng `list.insert` phải dịch các phần tử phía sau, nên tổng thời gian thêm là O(n). Các hàm lọc và gợi ý không duyệt danh mục bằng vòng lặp; lát cắt chỉ sao chép phần kết quả được trả về.
