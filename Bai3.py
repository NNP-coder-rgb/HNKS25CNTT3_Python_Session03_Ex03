# 1. Phân tích thiết kế và giải pháp
# Input: 
    # Mã nhân viên: employee_id, str
    # Họ tên nhân viên: full_name, str
    # Phòng ban công tác: department, srt
# Output 
# Một phiếu hồ sơ điện tử gồm đầy đủ thông tin nhữ
    # Mã nhân viên
    # Họ tên nhân viên
    # Phòng ban công tác của nhân viên
# Sử dụng vàng lặp for duyệt qua 3 nhân viên
# Thiết kế thuật toán
# Dùng vòng lặp for duyệt qua 3 lần
# Sau đó sử dụng câu lệnh điều kiện để loại bỏ những bẫy dữ liệu

# 2. Triển khai code

for count_employee in range(1,4):
    print(f'Đang xử lý nhân viên thứ {count_employee}')
    employee_id = input('Nhập vào ID của nhân viên: ')
    full_name = input('Nhập vào tên nhân viên: ')
    if employee_id == "" or full_name == "":
        print('[LỖi] Dữ liệu tên hoặc mã không hợp lệ! Hủy bỏ tạo hồ sơ cho nhân viên này!')
    else:
        department = input('Nhập vào phòng ban của nhân viên: ')

        print('\n\n=====================================')
        print('        PHIẾU HỒ SƠ NHÂN VIÊN')
        print('=====================================')
        print(f'ID: {employee_id}')
        print(f'Họ và tên: {full_name}')
        print(f'Phòng ban: {department}\n\n')





