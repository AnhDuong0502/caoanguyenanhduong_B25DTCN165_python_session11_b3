product_list = [
    {"product_id": "SP001", "product_name": "Áo polo nam", "price": 299000, "quantity": 20},
    {"product_id": "SP002", "product_name": "Quần kaki nam", "price": 399000, "quantity": 15},
    {"product_id": "SP003", "product_name": "Váy công sở nữ", "price": 459000, "quantity": 10}
]

def find_product(pid):
    for p in product_list:
        if p["product_id"] == pid:
            return p
    return None

while True:
    try:
        choice = int(input("""
===== HỆ THỐNG QUẢN LÝ SẢN PHẨM YODY =====
1. Hiển thị danh sách sản phẩm
2. Thêm sản phẩm mới
3. Cập nhật thông tin sản phẩm
4. Xóa sản phẩm theo mã
5. Thoát chương trình
"""))

        match choice:
            case 1:
                if len(product_list) == 0:
                    print("Danh sách sản phẩm hiện đang trống.")
                else:
                    print("Danh sách sản phẩm hiện tại:")
                    for i, p in enumerate(product_list, 1):
                        print(f"{i}. Mã SP: {p['product_id']} | Tên: {p['product_name']} | Giá: {p['price']} | Số lượng: {p['quantity']}")

            case 2:
                product_id = input("Nhập mã sản phẩm: ").strip().upper()
                name = input("Nhập tên sản phẩm: ").strip()
                try:
                    price = int(input("Nhập giá sản phẩm: "))
                    quantity = int(input("Nhập số lượng sản phẩm: "))
                    if price <= 0 or quantity <= 0:
                        print("Giá/Số lượng không hợp lệ")
                        continue
                except ValueError:
                    print("Giá/Số lượng không hợp lệ")
                    continue

                if find_product(product_id):
                    print("Mã sản phẩm bị trùng")
                else:
                    product_list.append({
                        "product_id": product_id,
                        "product_name": name,
                        "price": price,
                        "quantity": quantity
                    })
                    print("Thêm sản phẩm thành công")

            case 3:
                product_id = input("Nhập mã sản phẩm cần cập nhật: ").strip().upper()
                product = find_product(product_id)

                if not product:
                    print("Không tìm thấy mã sản phẩm cần cập nhật!")
                else:
                    name = input("Nhập tên mới: ").strip()
                    try:
                        price = int(input("Nhập giá mới: "))
                        quantity = int(input("Nhập số lượng mới: "))
                        if price <= 0 or quantity <= 0:
                            print("Giá/Số lượng không hợp lệ")
                            continue
                    except ValueError:
                        print("Giá/Số lượng không hợp lệ")
                        continue

                    product["product_name"] = name
                    product["price"] = price
                    product["quantity"] = quantity
                    print("Cập nhật thành công")

            case 4:
                product_id = input("Nhập mã sản phẩm cần xóa: ").strip().upper()
                product = find_product(product_id)

                if not product:
                    print("Không tìm thấy mã sản phẩm cần xoá!")
                else:
                    product_list.remove(product)
                    print("Xóa sản phẩm thành công")

            case 5:
                print("Thoát chương trình")
                break

            case _:
                print("Lựa chọn không hợp lệ, vui lòng nhập lại!")

    except ValueError:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")