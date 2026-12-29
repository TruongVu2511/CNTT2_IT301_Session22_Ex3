# Phân tích và thiết kế: lọc sản phẩm theo giá Nguyễn Kim

## 1. Input / Output
| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| Xem danh mục | Không có | Danh sách sản phẩm và tổng số sản phẩm | Danh mục rỗng thì in Có 0 sản phẩm |
| Lọc trong khoảng | Giá từ, giá đến (chuỗi) | Các sản phẩm có giá từ low đến high, tính cả hai đầu | Khoảng ngược báo Khoảng giá không hợp lệ |
| Lọc dưới mức giá | Giá (chuỗi) | Các sản phẩm có giá nhỏ hơn giá nhập | Không có sản phẩm thì in Có 0 sản phẩm |
| Lọc từ mức giá trở lên | Giá (chuỗi) | Các sản phẩm có giá lớn hơn hoặc bằng giá nhập | Không có sản phẩm thì in Có 0 sản phẩm |
| Gợi ý theo ngân sách | Ngân sách (chuỗi) | Sản phẩm đắt nhất không vượt ngân sách và sản phẩm rẻ nhất vượt ngân sách | Không tìm được thì in không có |
| Thêm sản phẩm | Giá, mã, tên (chuỗi) | Thêm sản phẩm và thông báo vị trí | Báo lỗi nếu giá, mã, tên sai hoặc mã đã tồn tại |
| Thoát | Không có | In tổng số sản phẩm và lời chào tạm biệt | Không có |

## 2. Luồng chương trình và menu phụ
### Luồng chương trình
1. Tạo danh mục sản phẩm bằng make_catalog().
2. Tạo tập codes chứa các mã sản phẩm hiện có.
3. Hiển thị menu chính.
4. Người dùng chọn chức năng:
   - Chọn 1: Hiển thị danh mục.
   - Chọn 2: Mở menu phụ lọc giá.
   - Chọn 3: Nhập ngân sách và tìm sản phẩm gợi ý.
   - Chọn 4: Nhập thông tin và thêm sản phẩm.
   - Chọn 5: In số sản phẩm và kết thúc.
5. Nếu dữ liệu không hợp lệ, in thông báo lỗi và quay lại menu.
6. Nếu chưa chọn thoát, tiếp tục hiển thị menu chính.

### Menu phụ lọc giá
1. Người dùng chọn cách lọc.
2. Nếu chọn 1, nhập giá từ và giá đến, gọi in_range().
3. Nếu chọn 2, nhập giá và gọi below().
4. Nếu chọn 3, nhập giá và gọi at_least().
5. Nếu chọn 4, quay lại menu chính.
6. Nếu chọn khác, báo lỗi lựa chọn lọc.

## 3. Mốc tìm cho bisect; bảng vị trí trên dữ liệu mẫu
Danh mục được sắp xếp theo bộ (giá, mã, tên).
Dữ liệu giá:
- 2.490.000
- 3.990.000
- 3.990.000
- 6.490.000
- 8.990.000
- 8.990.000
- 12.990.000
- 24.990.000
Các hàm bisect_left được dùng để tìm vị trí đầu tiên có giá lớn hơn hoặc bằng mốc tìm.
| Mốc tìm | Vị trí bisect_left |
|---|---:|
| (3.990.000,) | 1 |
| (4.000.000,) | 3 |
| (8.990.000,) | 4 |
| (9.000.000,) | 6 |

### Vì sao dùng bộ (giá,)?
Mỗi sản phẩm là một tuple gồm (giá, mã, tên).
Khi tìm bằng (giá,), tuple này ngắn hơn tuple sản phẩm. Nếu cùng giá, tuple ngắn hơn được xem là đứng trước các tuple sản phẩm có cùng giá.
Ví dụ:
(3990000,) đứng trước:
(3990000, "NK1002", "Máy lọc không khí")
Vì vậy, bisect_left(catalog, (3990000,)) trả về vị trí đầu tiên của nhóm sản phẩm giá 3.990.000.

## 4. Mốc "giá đến + 1"
Quy ước lọc trong khoảng là:
low <= giá <= high
Cần lấy cả sản phẩm có giá bằng low và bằng high.
- Mốc đầu: bisect_left(catalog, (low,))
- Mốc cuối: bisect_left(catalog, (high + 1,))
Sau đó lấy lát cắt catalog[start:end].
Ví dụ lọc từ 3.990.000 đến 8.990.000:
- bisect_left(catalog, (3990000,)) = 1
- bisect_left(catalog, (8990001,)) = 6
- Lấy catalog[1:6], kết quả có 5 sản phẩm.
Nếu dùng bisect_right(catalog, (8990000,)), kết quả không đúng vì tuple (8990000,) đứng trước các tuple sản phẩm có cùng giá. bisect_right sẽ không đi qua các sản phẩm đó, dẫn đến bỏ sót sản phẩm có giá đúng bằng giá đến.
Dùng high + 1 giúp lấy được toàn bộ sản phẩm có giá bằng high.

## 5. Big-O
Gọi n là số sản phẩm trong danh mục, k là số sản phẩm được trả về.
### Lọc sản phẩm
- bisect_left tìm vị trí trong O(log n).
- Lát cắt tạo list kết quả trong O(k).
Vì vậy, độ phức tạp là O(log n + k).

### Gợi ý theo ngân sách
- Dùng bisect_left để tìm vị trí trong O(log n).
- Lấy sản phẩm trước và tại vị trí tìm được trong O(1).
Độ phức tạp: O(log n).

### Thêm sản phẩm
- Tìm vị trí chèn bằng bisect_left: O(log n).
- Chèn vào list bằng insert: O(n) trong trường hợp xấu nhất vì phải dịch chuyển các phần tử.
Độ phức tạp tổng thể: O(n).