list_manager = []
auto_id = 100

while True: 
    print("""
        QUẢN LÝ NHÂN SỰ - STAFF MANAGER
        1. Thêm nhân viên mới
        2. Danh sách nhân viên
        3. Tìm kiêm nhân viên (theo mã)
        4. Xóa nhân viên khỏi hệ thông
        5. Thoát chương trình
""")
    try: 
        choice = int(input("Nhập lựa chọn:"))
    except ValueError: 
        print("Dữ liệu không hợp lệ!!!")
        continue

    match choice : 
        case 1:
            auto_id += 1
            while True: 
                name = input("Nhập tên nhân viên:").strip()
                if(len(name) == 0): 
                    print("Tên nhân viên không được để trống")
                else: 
                    break 
            while True: 
                
                try:
                    salary = float(input("Nhập luong: "))
                    if(salary < 0 ): 
                        print("Lương không được âm")
                    else: 
                        break
                except: 
                    print("Vui lòng nhập dữ liệu hợp lệ!!!")
                    continue
            new_staff = {
                "id":auto_id, 
                "name": name, 
                "salary":salary
            }
            list_manager.append(new_staff)
            print("thêm nhân viên thành công!!!")
        
        case 2: 
            if(len(list_manager)== 0): 
                    print("Chưa có dữ liệu ")
                    continue 
            
            for i in range(len(list_manager)): 
                print(f"{list_manager[i]['id']}--{list_manager[i]['name']}--{list_manager[i]['salary']}")

        case 3:  
            try: 
                find_id = int(input("Nhập id cần tìm:"))

            except ValueError: 
                print("Dữ liệu không hợp lệ") 
                continue
            found = False
            for item in list_manager: 
                if(find_id == item["id"]): 
                    found = True
                    print(item)
                    break 
            if  found == False :
                print(f"Không tìm thấy id:{find_id}")
        case 4: 
            try: 
                id_delete = int(input("Nhập id cần tìm:"))

            except ValueError: 
                print("Dữ liệu không hợp lệ") 
                continue
            found = False
            for item in list_manager: 
                if(id_delete == item["id"]): 
                    found = True
                    list_manager.remove(item)
                    print(" Đã xóa nhân viên thành công !!!")
                    break 
            if  found == False:
                print(f"Không tìm thấy id:{id_delete}")

        case 5: 
            print("Thoát chương trình!!!")
            break