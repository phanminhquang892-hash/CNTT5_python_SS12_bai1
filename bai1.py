"""
Input
Dữ liệu                    Kiểu
Lựa chọn menu              int
Mã sản phẩm                string
Tên sản phẩm               string
Số lượng                   int
Đơn giá                    int

Output
Danh sách sản phẩm
Tổng số lượng sản phẩm
Tổng tiền giỏ hàng
Thông báo thêm thành công
Thông báo cập nhật thành công
Thông báo xóa thành công
Thông báo lỗi dữ liệu
Thông báo thoát chương trình
"""

cart_items = [
    {
        "id": "P001",
        "name": "Dien thoai iPhone 15",
        "number": 1,
        "price": 25000000
    },
    {
        "id": "P002",
        "name": "Op lung Silicon",
        "number": 2,
        "price": 150000
    }
]

while True:
    print("\n===== HỆ THỐNG QUẢN LÝ GIỎ HÀNG AMAZON =====")
    print("1. Xem chi tiết giỏ hàng và tổng tiền")
    print("2. Thêm sản phẩm mới hoặc tăng số lượng")
    print("3. Cập nhật số lượng sản phẩm")
    print("4. Xóa sản phẩm khỏi giỏ hàng")
    print("5. Thoát chương trình")

    try:
        choice = int(input("Nhập lựa chọn: "))
    except:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
        continue

    match choice:
        case 1:
            if len(cart_items) == 0:
                print("Giỏ hàng đang trống.")
            else:
                total_number = 0
                total_money = 0
                print("\nDANH SÁCH SẢN PHẨM TRONG GIỎ HÀNG")

                for index, product in enumerate(cart_items, start=1):
                    item_total = product["number"] * product["price"]
                    total_number += product["number"]
                    total_money += item_total

                    print(
                        f"{index}. "
                        f"Mã: {product['id']} | "
                        f"Tên: {product['name']} | "
                        f"Số lượng: {product['number']} | "
                        f"Đơn giá: {product['price']} | "
                        f"Thành tiền: {item_total}"
                    )
                print(f"\nTổng số lượng sản phẩm: {total_number}")
                print(f"Tổng tiền giỏ hàng: {total_money}")

        case 2:
            product_id = input("Nhập mã sản phẩm: ").strip().upper()
            product_name = input("Nhập tên sản phẩm: ")

            try:
                number = int(input("Nhập số lượng: "))
                price = int(input("Nhập đơn giá: "))
                if number <= 0 or price < 0:
                    print("Số lượng hoặc đơn giá không hợp lệ!")

                else:
                    flag = 0
                    for product in cart_items:
                        if product["id"] == product_id:

                            product["number"] += number
                            flag = 1
                            print("Đã cộng dồn số lượng sản phẩm!")
                            break
                    if flag == 0:
                        new_product = {
                            "id": product_id,
                            "name": product_name,
                            "number": number,
                            "price": price
                        }
                        cart_items.append(new_product)
                        print("Thêm sản phẩm thành công!")
            except:
                print("Số lượng hoặc đơn giá không hợp lệ!")
                
        case 3:
            product_id = input("Nhập mã sản phẩm cần cập nhật: ").strip().upper()
            flag = 0
            for product in cart_items:
                if product["id"] == product_id:
                    flag = 1
                    try:
                        new_number = int(input("Nhập số lượng mới: "))
                        if new_number <= 0:
                            print("Số lượng không hợp lệ!")
                        else:
                            product["number"] = new_number
                            print("Cập nhật số lượng thành công!")
                    except:
                        print("Số lượng không hợp lệ!")
                    break
            if flag == 0:
                print("Mã sản phẩm không tồn tại trong giỏ hàng.")
        case 4:
            product_id = input("Nhập mã sản phẩm cần xóa: ").strip().upper()
            flag = 0
            for product in cart_items:
                if product["id"] == product_id:
                    cart_items.remove(product)
                    flag = 1
                    print("Xóa sản phẩm thành công!")
                    break
            if flag == 0:
                print("Mã sản phẩm không tồn tại trong giỏ hàng.")
        case 5:
            print("Thoát chương trình.")
            break
        case _:
            print("Lựa chọn không hợp lệ, vui lòng nhập lại!")