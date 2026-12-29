"""Chương trình menu dòng lệnh lọc sản phẩm theo giá Nguyễn Kim. Chạy: python main.py"""
from loc_gia import make_catalog, money, check_price, in_range, below, at_least, suggest, add_product


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== NGUYỄN KIM - LỌC SẢN PHẨM THEO GIÁ =====")
    print("1. Xem danh mục")
    print("2. Lọc theo giá")
    print("3. Gợi ý theo ngân sách")
    print("4. Thêm sản phẩm")
    print("5. Thoát")


def show_rows(rows):
    """Có sẵn. In từng dòng "1. NK1007 | Nồi chiên không dầu | 2.490.000đ" và dòng tổng."""
    for k, (price, code, name) in enumerate(rows, 1):
        print("%d. %s | %s | %s" % (k, code, name, money(price)))
    print("Có %d sản phẩm" % len(rows))


def filter_menu(catalog):
    """Menu phụ lọc giá: 1 trong khoảng, 2 dưới mức giá, 3 từ mức giá trở lên, 4 quay lại."""
    print("1. Trong khoảng giá")
    print("2. Dưới mức giá")
    print("3. Từ mức giá trở lên")
    print("4. Quay lại")

    choice = input("Chọn cách lọc (1-4): ")
    if choice == "4":
        return
    try:
        if choice == "1":
            # Nhập giá bắt đầu và giá kết thúc.
            low = check_price(input("Giá từ: "))
            high = check_price(input("Giá đến: "))
            rows = in_range(catalog, low, high)
            show_rows(rows)
        elif choice == "2":
            # Lọc sản phẩm có giá nhỏ hơn mức nhập.
            price = check_price(input("Giá: "))
            rows = below(catalog, price)
            show_rows(rows)
        elif choice == "3":
            # Lọc sản phẩm có giá từ mức nhập trở lên.
            price = check_price(input("Giá: "))
            rows = at_least(catalog, price)
            show_rows(rows)
        else:
            raise ValueError("Lựa chọn lọc phải từ 1 đến 4")
    except ValueError as error:
        print("Lỗi:", error)


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    # Tạo danh mục sản phẩm ban đầu.
    catalog = make_catalog()
    # Tạo tập mã để kiểm tra mã trùng.
    codes = {product[1] for product in catalog}
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ")
        if choice == "1":
            # Xem toàn bộ danh mục.
            show_rows(catalog)
        elif choice == "2":
            # Mở menu lọc theo giá.
            filter_menu(catalog)
        elif choice == "3":
            # Gợi ý sản phẩm theo ngân sách.
            try:
                budget = check_price(input("Ngân sách: "))
                best, next_product = suggest(catalog, budget)
                if best is None:
                    print("Vừa túi tiền nhất: không có")
                else:
                    price, code, name = best
                    print(
                        "Vừa túi tiền nhất: %s | %s | %s"
                        % (code, name, money(price))
                    )
                if next_product is None:
                    print("Rẻ nhất vượt ngân sách: không có")
                else:
                    price, code, name = next_product
                    print(
                        "Rẻ nhất vượt ngân sách: %s | %s | %s"
                        % (code, name, money(price))
                    )
            except ValueError as error:
                print("Lỗi:", error)
        elif choice == "4":
            # Thêm sản phẩm mới.
            try:
                price_text = input("Giá: ")
                code = input("Mã sản phẩm: ")
                name = input("Tên sản phẩm: ")
                product, position = add_product(
                    catalog, codes, price_text, code, name
                )
                print("Đã thêm %s ở vị trí %d" % (product[1], position + 1))
            except ValueError as error:
                print("Lỗi:", error)
        elif choice == "5":
            # Thoát chương trình.
            print("Danh mục có %d sản phẩm. Tạm biệt!" % len(catalog))
            break

        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()