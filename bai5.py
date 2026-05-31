product_list = [
    {
        "product_id": "SP001",
        "product_name": "Áo polo nam",
        "price": 299000,
        "quantity": 20,
        "sold": 5,
        "returned": 1,
        "discount": 0
    },
    {
        "product_id": "SP002",
        "product_name": "Quần kaki nam",
        "price": 399000,
        "quantity": 8,
        "sold": 3,
        "returned": 0,
        "discount": 10
    },
    {
        "product_id": "SP003",
        "product_name": "Váy công sở nữ",
        "price": 459000,
        "quantity": 3,
        "sold": 7,
        "returned": 1,
        "discount": 15
    }
]

while True:
    choice = int(input("""===== HỆ THỐNG QUẢN LÝ GIAO DỊCH CỬA HÀNG YODY =====
    1. Hiển thị danh sách sản phẩm
    2. Bán sản phẩm cho khách hàng
    3. Xử lý đổi trả sản phẩm
    4. Áp dụng giảm giá cho sản phẩm
    5. Nhập thêm hàng vào kho cửa hàng
    6. Thoát chương trình))
    Mời bạn chọn chức năng(1-4): """))

    match choice:
        case 1:
            if not product_list:
                print("Danh sách sản phẩm hiện đang trống.")
            else:
                print("\nDanh sách sản phẩm hiện tại:")
                for i, p in enumerate(product_list, 1):
                    if p["quantity"] == 0:
                        status = "Hết hàng"
                    elif p["quantity"] <= 5:
                        status = "Sắp hết hàng"
                    else:
                        status = "Còn hàng"
                    print(
                        f"{i}. Mã SP: {p['product_id']} | Tên: {p['product_name']} | "
                        f"Giá: {p['price']} | Tồn kho: {p['quantity']} | "
                        f"Đã bán: {p['sold']} | Đổi trả: {p['returned']} | "
                        f"Giảm giá: {p['discount']}% | Trạng thái: {status}"
                    )
        case 2:
            print('Bán sản phẩm cho khách hàng')
            raw_id = input('Nhập mã sản phẩm muốn mua: ').strip().upper()
            raw_qty = input('Nhập số lượng khách mua: ').strip()

            target_prd = None
            for item in product_list:
                if item['product_id'] == raw_id:
                    target_prd = item
                    break

            if target_prd is None:
                print('Sản phẩm không tồn tại')
                continue
            if not raw_qty.isdigit():
                print('Số lượng mua phải nguyên dương hợp lệ')
                continue
            int_qty = int(raw_qty)
            if int_qty <= 0:
                print('Số lượng khách mua phải > 0')
                continue
            if int_qty > target_prd['quantity']:
                print("Số lượng trong kho không đủ để bán")
                continue

            price_after = target_prd["price"] * (100 - target_prd["discount"]) / 100
            total = price_after * int_qty
            target_prd["quantity"] -= int_qty
            target_prd["sold"] += int_qty
            
            print(f"Giao dịch thành công!")
            print(f"Tổng tiền khách cần thanh toán: {total:,}")

        case 3:
            raw_id = input("Nhập mã sản phẩm khách muốn đổi/trả: ").strip().upper() 
            raw_qty = input("Nhập số lượng đổi/trả: ").strip()

            target_prod = None
            for item in product_list:
                if item["product_id"] == raw_id:
                    target_prod = item
                    break

            if target_prod is None:
                print("Không tìm thấy sản phẩm cần đổi trả")
                continue
            if not raw_qty.isdigit():
                print("Số lượng đổi trả phải là số nguyên dương")
                continue
            int_qty = int(raw_qty)
            if int_qty <= 0:
                print("Số lượng đổi trả phải lớn hơn 0")
                continue
            if int_qty > target_prod["sold"]:
                print("Số lượng đổi/trả không được vượt quá số lượng đã bán")
                continue
            target_prod["sold"] -= int_qty
            target_prod["quantity"] += int_qty
            target_prod["returned"] += int_qty
            price_after_discount = target_prod["price"] * (100 - target_prod["discount"]) / 100
            refund_amount = price_after_discount * int_qty
            
            print(f"Số tiền cần hoàn lại cho khách: {refund_amount:,}")

        case 4:
            raw_id = input("Nhập mã sản phẩm cần áp dụng giảm giá: ").strip().upper()  # bẫy 1 chuẩn hoá mã sp
            raw_discount = input("Nhập phần trăm giảm giá (0 - 70): ").strip()

            target_prod = None
            for item in product_list:
                if item["product_id"] == raw_id:
                    target_prod = item
                    break
                    
            if target_prod is None:
                print("Không tìm thấy sản phẩm trên hệ thống!")
                continue
            if not raw_discount.isdigit():
                print("Phần trăm giảm giá không hợp lệ")
                continue    
            int_discount = int(raw_discount)
            if not (0 <= int_discount <= 70):
                print("Phần trăm giảm giá không hợp lệ")
                continue

            target_prod["discount"] = int_discount
            print(f"Đã áp dụng mức giảm giá {int_discount}%")

        case 5:
            raw_id = input("Nhập mã sản phẩm cần nhập thêm: ").strip().upper()  # bẫy 1 chuẩn hoá mã sp
            raw_qty = input("Nhập số lượng nhập thêm: ").strip()

            target_prod = None
            for item in product_list:
                if item["product_id"] == raw_id:
                    target_prod = item
                    break 
            if target_prod is None:
                print("Không tìm thấy sản phẩm trên hệ thống")
                continue
            if not raw_qty.isdigit():
                print("[Số lượng nhập thêm phải là số nguyên dương hợp lệ")
                continue
            int_qty = int(raw_qty)
            if int_qty <= 0:
                print("Số lượng nhập thêm phải lớn hơn 0")
                continue
            target_prod["quantity"] += int_qty
            print(f"Thành công")

        case 6:
            print("Thoát chương trình.")
            break
            
        case _:
            print("Lựa chọn không hợp lệ, vui lòng nhập lại!")