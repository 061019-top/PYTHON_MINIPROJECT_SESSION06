qty_laptop = 0
qty_phone = 0
qty_tablet = 0

while True:
    print("\n" + "="*35)
    print("      HỆ THỐNG QUẢN LÝ KHO")
    print("="*35)
    print("1. Xem báo cáo tồn kho hiện tại")
    print("2. Thực hiện Nhập kho")
    print("3. Thực hiện Xuất kho")
    print("4. Cảnh báo hàng tồn kho thấp")
    print("5. Thoát chương trình")
    print("="*35)
    
    choice = input("Vui lòng chọn chức năng (1-5): ")
    
    if choice == '5':
        print("\n=> Đã thoát hệ thống.")
        break
        
    elif choice == '1':
        print("\n--- BÁO CÁO TỒN KHO ---")
        
        print(f"Laptop        ({qty_laptop}): ", end="")
        for _ in range(qty_laptop):
            print("*", end="")
        print() 
        
        print(f"Điện thoại    ({qty_phone}): ", end="")
        for _ in range(qty_phone):
            print("*", end="")
        print()
        
        print(f"Máy tính bảng ({qty_tablet}): ", end="")
        for _ in range(qty_tablet):
            print("*", end="")
        print()

    elif choice == '2':
        print("\n--- NHẬP KHO ---")
        print("1. Laptop | 2. Điện thoại | 3. Máy tính bảng")
        item_type = input("Chọn mặt hàng muốn nhập (1/2/3): ")
        
        if item_type not in ['1', '2', '3']:
            print("=> Lựa chọn không hợp lệ.")
            continue
            
        while True:
            amount = int(input("Nhập số lượng muốn thêm vào kho: "))
            if amount < 0:
                print("=> Lỗi: Số lượng không được âm.")
            else:
                break 
                
        if item_type == '1':
            qty_laptop += amount
        elif item_type == '2':
            qty_phone += amount
        elif item_type == '3':
            qty_tablet += amount
            
        print(f"=> Nhập thành công {amount} sản phẩm.")

    elif choice == '3':
        print("\n--- XUẤT KHO ---")
        print("1. Laptop | 2. Điện thoại | 3. Máy tính bảng")
        item_type = input("Chọn mặt hàng muốn xuất (1/2/3): ")
        
        if item_type not in ['1', '2', '3']:
            print("=> Lựa chọn không hợp lệ.")
            continue
            
        while True:
            amount = int(input("Nhập số lượng muốn xuất kho: "))
            if amount < 0:
                print("=> Lỗi: Số lượng xuất không được âm.")
            else:
                break
                
        if item_type == '1':
            if amount > qty_laptop:
                print("=> LỖI: Kho không đủ hàng!")
            else:
                qty_laptop -= amount
                print(f"=> Xuất thành công {amount} Laptop.")
                
        elif item_type == '2':
            if amount > qty_phone:
                print("=> LỖI: Kho không đủ hàng!")
            else:
                qty_phone -= amount
                print(f"=> Xuất thành công {amount} Điện thoại.")
                
        elif item_type == '3':
            if amount > qty_tablet:
                print("=> LỖI: Kho không đủ hàng!")
            else:
                qty_tablet -= amount
                print(f"=> Xuất thành công {amount} Máy tính bảng.")

    elif choice == '4':
        print("\n--- CẢNH BÁO TỒN KHO ---")
        muc_canh_bao = 5
        co_canh_bao = False
        
        if qty_laptop < muc_canh_bao:
            print(f"! CẢNH BÁO: Laptop sắp hết (Còn {qty_laptop})")
            co_canh_bao = True
        if qty_phone < muc_canh_bao:
            print(f"! CẢNH BÁO: Điện thoại sắp hết (Còn {qty_phone})")
            co_canh_bao = True
        if qty_tablet < muc_canh_bao:
            print(f"! CẢNH BÁO: Máy tính bảng sắp hết (Còn {qty_tablet})")
            co_canh_bao = True
            
        if not co_canh_bao:
            print("=> Kho ổn định.")

    else:
        print("\n=> CẢNH BÁO: Chức năng không tồn tại!")