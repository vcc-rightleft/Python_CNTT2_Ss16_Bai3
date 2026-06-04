"""
HỆ THỐNG QUẢN LÝ BỆNH NHÂN NỘI TRÚ RIKKEI HOSPITAL
Định dạng file nộp: HNKS25CNTT1_Python_Session01_Ex01
"""
patients = [
    ["BN001", "Nguyen Van A", "Nam", "Viem Phoi"],
    ["BN002", "Tran Thi B", "Nu", "Sot Xuat Huyet"]
]

def validate_gender(gender_input):
    """
    Kiểm tra tính hợp lệ của giới tính nhập vào.
    Loại bỏ khoảng trắng thừa, chuyển về chữ thường để so sánh.
    """
    cleaned_gender = gender_input.strip().lower()
    if cleaned_gender in ["nam", "nu"]:
        return True
    return False


def find_patient_index(patient_list, patient_id):
    """
    Tìm vị trí (index) của bệnh nhân trong hệ thống qua mã BN.
    Trả về index nếu tìm thấy, ngược lại trả về -1.
    """
    # Chuẩn hóa mã tìm kiếm đầu vào trước khi đối chiếu
    search_id = patient_id.strip().upper()
    
    for index in range(len(patient_list)):
        # patient_list[index][0] chính là Mã BN của bệnh nhân hiện tại
        if patient_list[index][0] == search_id:
            return index
    return -1


def display_patients(patient_list):
    """Chức năng 1: Hiển thị danh sách bệnh nhân đang điều trị"""
    print("\n----- DANH SÁCH BỆNH NHÂN ĐANG ĐIỀU TRỊ -----")
    
    # Kiểm tra bẫy danh sách rỗng (Edge Case 3)
    if not patient_list:
        print("Hiện không có bệnh nhân nào đang điều trị.")
        return
        
    for i, patient in enumerate(patient_list, start=1):
        print(f"{i}. Mã: {patient[0]} | Tên: {patient[1]:<13} | Giới tính: {patient[2]:<4} | Bệnh: {patient[3]}")


def add_patient(patient_list):
    """Chức năng 2: Tiếp nhận bệnh nhân mới vào hệ thống với các bước validate nghiêm ngặt"""
    print("\n----- TIẾP NHẬN BỆNH NHÂN MỚI -----")
    
    # Bước 1: Nhập và kiểm tra Mã bệnh nhân
    raw_id = input("Nhập mã bệnh nhân: ")
    if not raw_id.strip():
        print("Mã bệnh nhân không được để trống!")
        return
    
    # Kiểm tra bẫy trùng mã bệnh nhân (Edge Case 1)
    if find_patient_index(patient_list, raw_id) != -1:
        print("Mã bệnh nhân đã tồn tại trong hệ thống, vui lòng kiểm tra lại!")
        return
        
    # Bước 2: Nhập và kiểm tra Tên bệnh nhân
    raw_name = input("Nhập tên bệnh nhân: ")
    if not raw_name.strip():
        print("Tên bệnh nhân không được để trống!")
        return
        
    # Bước 3: Nhập và kiểm tra Giới tính (Vòng lặp bẫy nhập sai - Edge Case 2)
    while True:
        raw_gender = input("Nhập giới tính Nam/Nu: ")
        if validate_gender(raw_gender):
            break
        print("\nGiới tính không hợp lệ, vui lòng nhập lại!")
        
    # Bước 4: Nhập và kiểm tra Chẩn đoán bệnh
    raw_disease = input("Nhập chẩn đoán bệnh: ")
    if not raw_disease.strip():
        print("Chẩn đoán bệnh không được để trống!")
        return

    # CHUẨN HÓA CHUỖI BẮT BUỘC THEO ĐÚNG TIÊU CHUẨN NGHIỆP VỤ
    final_id = raw_id.strip().upper()                   
    final_name = raw_name.strip().title()                 
    final_gender = raw_gender.strip().title()             
    final_disease = raw_disease.strip().capitalize()       

    # Gói thông tin thành list con và thêm vào hệ thống
    new_patient_record = [final_id, final_name, final_gender, final_disease]
    patient_list.append(new_patient_record)
    print("\nTiếp nhận bệnh nhân thành công!")


def update_diagnosis(patient_list):
    """Chức năng 3: Cập nhật thông tin chẩn đoán bệnh dựa trên mã BN"""
    print("\n----- CẬP NHẬT CHẨN ĐOÁN BỆNH -----")
    
    raw_id = input("Nhập mã bệnh nhân cần cập nhật: ")
    if not raw_id.strip():
        print("Mã bệnh nhân không được để trống!")
        return
        
    # Sử dụng helper function tìm kiếm vị trí hồ sơ
    index = find_patient_index(patient_list, raw_id)
    
    if index == -1:
        print(f"Không tìm thấy hồ sơ mang mã {raw_id.strip().upper()}!")
    else:
        # Hiển thị thông tin đối chiếu trước khi sửa
        print(f"Tìm thấy bệnh nhân: {patient_list[index][1]}")
        print(f"Chẩn đoán hiện tại: {patient_list[index][3]}")
        
        raw_new_disease = input("Nhập chẩn đoán mới: ")
        if not raw_new_disease.strip():
            print("Chẩn đoán bệnh không được để trống!")
            return
            
        # Chuẩn hóa chẩn đoán mới và cập nhật vào index 3 của list con
        patient_list[index][3] = raw_new_disease.strip().capitalize()
        print("Cập nhật chẩn đoán bệnh thành công!")


def search_by_disease(patient_list):
    """Chức năng 4: Tìm kiếm linh hoạt và thống kê bệnh nhân theo tên bệnh"""
    print("\n----- TÌM KIẾM BỆNH NHÂN THEO TÊN BỆNH -----")
    
    search_keyword = input("Nhập từ khóa tên bệnh: ")
    if not search_keyword.strip():
        print("Từ khóa tìm kiếm không được để trống!")
        return
        
    keyword_lower = search_keyword.strip().lower()
    found_count = 0
    print("Kết quả tìm kiếm:")
    
    # Duyệt tuyến tính qua list để tìm kiếm chuỗi con (substring)
    for index, patient in enumerate(patient_list):
        # Chuyển đổi tên bệnh của bệnh nhân về chữ thường để so sánh không phân biệt hoa/thường
        if keyword_lower in patient[3].lower():
            found_count += 1
            print(f"{found_count}. Mã: {patient[0]} | Tên: {patient[1]} | Giới tính: {patient[2]} | Bệnh: {patient[3]}")
            
    if found_count == 0:
        print("Không tìm thấy bệnh nhân nào phù hợp.")
        
    print(f"\nCó tổng cộng {found_count} bệnh nhân mắc bệnh liên quan đến '{search_keyword}'.")


def main():
    while True:
        # Hiển thị giao diện menu hệ thống terminal
        print("\n===== HỆ THỐNG QUẢN LÝ BỆNH NHÂN RIKKEI =====")
        print("1. Hiển thị danh sách bệnh nhân")
        print("2. Tiếp nhận bệnh nhân mới")
        print("3. Cập nhật chẩn đoán bệnh theo mã BN")
        print("4. Tìm kiếm và thống kê theo tên bệnh")
        print("5. Thoát chương trình")
        print("===========================================")
        
        choice = input("Nhập lựa chọn của bạn: ")
        
        # Điều hướng xử lý dựa trên lựa chọn người dùng
        if choice == "1":
            display_patients(patients)
        elif choice == "2":
            add_patient(patients)
        elif choice == "3":
            update_diagnosis(patients)
        elif choice == "4":
            search_by_disease(patients)
        elif choice == "5":
            print("\nCảm ơn bác sĩ đã sử dụng hệ thống!")
            break
        else:
            # Xử lý bẫy nhập sai lựa chọn menu (Edge Case 4)
            print("\nLựa chọn không hợp lệ, vui lòng nhập số từ 1-5!")

# Điểm kích hoạt chương trình chạy thực tế
if __name__ == "__main__":
    main()