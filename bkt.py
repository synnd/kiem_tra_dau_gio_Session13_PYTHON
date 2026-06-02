employee =[]
employee_id = 101

while True:
    print('''
        ==========================================
            QUẢN LÝ NHÂN SỰ - STAFF MANAGER
        ==========================================
        1. Thêm nhân viên mới
        2. Danh sach nhan vien
        3. Tìm kiem nhân viên (theo mã)
        4. Xóa nhân viên khỏi hệ thông
        5. Thoat chương trinh
        ==========================================  
        ''')
    choice = input("Nhập lựa chọn chức năng : ").strip()
    
    match choice:
        case '1':
            
            employee_name = input("Nhập tên nhân viên: ").strip()
            while not employee_name:
                print("Tên nhân viên không được trống!!")
                employee_name = input("Nhập lại tên nhân viên: ").strip()
            
            employee_salary = input("Nhập lương nhân viên : ").strip()
            
            while not employee_salary or float(employee_salary) <=0 : 
                print("Mức lương không được hợp lệ!!!")
                employee_salary=input("Nhập lại lương nhân viên: ")
            employee_salary=float(employee_salary)
            
            new_employee = {
                'id': employee_id,
                'name': employee_name,
                'salary': employee_salary
            }
            employee.append(new_employee)
            print(f"Thêm nhân viên thành công!!! ID: {employee_id}")
            employee_id+=1
        case '2':
            if not employee:
                print("Danh sách nhân viên trống!!!")
            else:
                print(f"{'ID':<15} | {'TÊN NHÂN VIÊN':<30} | {'MỨC LƯƠNG':<15}")
                print("-"*60)
                for index, emp in enumerate(employee):
                    print(f"{emp['id']:<15} | {emp['name']:<30} | {emp['salary']:<15}")
                print("-"*60)
        case '3':
            if not employee:
                print("Danh sách nhân viên trống!!!")
            else:
                search_id = input("Nhập id nhân viên cần tìm kiếm: ").strip()
                if not search_id :
                    print("ID nhân viên không được để rỗng!!!")
                    continue
                search_id = int(search_id)
                
                found_emp = None
                for i, emp in enumerate(employee):
                    if emp['id'] == search_id:
                        found_emp = emp
                        break
                if found_emp is None:
                    print(f"Không tìm thấy nhân viên có ID: {search_id}")
                else:
                    print(f"{'ID':<15} | {'TÊN NHÂN VIÊN':<30} | {'MỨC LƯƠNG':<15}")
                    print("-"*60)
                    print(f"{found_emp['id']:<15} | {found_emp['name']:<30} | {found_emp['salary']:<15}")
                
        case '4':
            if not employee:
                print("Danh sách nhân viên trống!!!")
            else:
                delete_id = input("Nhập ID nhân viên cần xóa khỏi danh sách: ").strip()
                if not delete_id:
                    print("Không được để trống ID!!!")
                    continue
                delete_id = int(delete_id)

                found_emp = None
                for i, emp in enumerate(employee):
                    if emp['id'] == delete_id:
                        found_emp = i
                        break
                if found_emp is None:
                    print(f"Không tìm thấy nhân viên có ID: {delete_id}")
                else:
                    employee.pop(found_emp)
                    print(f"Xóa thành công nhân viên ID {found_emp}")
                    
        case '5':
            print("THOÁT CHƯƠNG TRÌNH!!!")
            break
        case _:
            print("Lựa chọn không hợp lệ! Vui lòng nhập lại")