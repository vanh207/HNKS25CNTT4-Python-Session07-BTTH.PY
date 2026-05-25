
import time 
from datetime import datetime
year_now = datetime.now().year 
raw_input = "   nGuyen vaN aN ; 2004    "
LINE =  "=" * 30
name = raw_input.strip().split(" ; ")[0].title()
Dob = int(raw_input.strip().split(" ; ")[1])
year = year_now - Dob
name_id = name.split(" ")[-1] + str(Dob)[-2:]

while True:
    choose = int(input(
"===== HỆ THỐNG XỬ LÝ THÀNH VIÊN ===== \n"
"1. Hiển thị chuỗi dữ liệu gốc \n"
"2. Chuẩn hóa Họ tên và tính Tuổi \n"
"3. Tạo Mã ID và Email tự động \n"
"4. Thoát chương trình \n"
"===================================== \n"
"Nhập lựa chọn của bạn (1-4):"
))
    match choose:
        case 1:
           print()
           print(
               "Chuỗi dữ liệu gốc hiện tại: \n"
               f"'{raw_input}'"
               "\n"
            ) 
        case 2:
            print()
            print(
                "[KẾT QUẢ CHUẨN HÓA DỮ LIỆU] \n"
                f"- Họ và tên: {name} \n"
                f"- Tuổi hiện tại: {year} \n"    
            ) 
                      
        case 3:
            Email = ""
            for i in name.split():
                Email += i[0].lower()
            Email += "@company.com"
            
            CHUOI = "THẺ THÀNH VIÊN MỚI"
            print()
            print(LINE)
            print(f"{CHUOI:^30}")
            print(LINE)
            print(
                f"Họ và tên     :   {name} \n"
                f"Mã ID         :   {name_id} \n"
                f"Email         :   {Email} \n"
            )
        case 4:
            message = "Cảm ơn vì đã sử dụng chương trình "
            End = "DEMON OUT:>"
            for i in message:
                print(i, end = "", flush=True)
                time.sleep(0.05)\
            
            print()
            print()
            time.sleep(0.5)
            for k in End:
                print(k, end = "", flush= True)
                time.sleep(0.08)
                
            break
        case _:
            print("Lỗi chỉ được chọn từ 1 -> 4 ! \n")
    