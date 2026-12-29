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
    choice = input("Chọn cách lọc (1-4): ").strip()

    if choice == "4":
        return
    if choice not in ("1", "2", "3"):
        print("Lỗi: Lựa chọn lọc phải từ 1 đến 4")
        return

    try:
        if choice == "1":
            low = check_price(input("Giá từ: "))
            high = check_price(input("Giá đến: "))
            show_rows(in_range(catalog, low, high))
        elif choice == "2":
            price = check_price(input("Giá: "))
            show_rows(below(catalog, price))
        else:
            price = check_price(input("Giá: "))
            show_rows(at_least(catalog, price))
    except ValueError as error:
        print("Lỗi: %s" % error)


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    catalog = make_catalog()
    codes = {product[1] for product in catalog}

    while True:
        show_menu()
        try:
            choice = input("Chọn chức năng (1-5): ").strip()
        except EOFError:
            return

        if choice == "1":
            show_rows(catalog)
        elif choice == "2":
            filter_menu(catalog)
        elif choice == "3":
            try:
                budget = check_price(input("Ngân sách: "))
                best, next_product = suggest(catalog, budget)
                best_text = "không có" if best is None else "%s | %s | %s" % (
                    best[1], best[2], money(best[0]))
                next_text = "không có" if next_product is None else "%s | %s | %s" % (
                    next_product[1], next_product[2], money(next_product[0]))
                print("Vừa túi tiền nhất: %s" % best_text)
                print("Rẻ nhất vượt ngân sách: %s" % next_text)
            except ValueError as error:
                print("Lỗi: %s" % error)
        elif choice == "4":
            try:
                price_text = input("Giá: ")
                code = input("Mã sản phẩm: ")
                name = input("Tên sản phẩm: ")
                product, position = add_product(catalog, codes, price_text, code, name)
                print("Đã thêm %s ở vị trí %d" % (product[1], position + 1))
            except ValueError as error:
                print("Lỗi: %s" % error)
        elif choice == "5":
            print("Danh mục có %d sản phẩm. Tạm biệt!" % len(catalog))
            return
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
