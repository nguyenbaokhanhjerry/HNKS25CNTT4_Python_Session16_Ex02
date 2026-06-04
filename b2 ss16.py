# Danh sách thuốc ngày hôm qua (Lịch sử bệnh án cần giữ nguyên)
yesterday_prescription = ["Panadol", "Vitamin C", "Amoxicillin"]

# Hàm tạo và cập nhật đơn thuốc cho ngày mới
def update_prescription(old_prescription):
    # Lập trình viên cố gắng sao chép đơn thuốc sang ngày mới
    new_prescription = old_prescription
    # Cố gắng đổi tên thuốc ở vị trí đầu tiên (index 0) từ Panadol thành Paracetamol
    new_prescription[0].replace("Panadol", "Paracetamol")
    # Thêm thuốc mới cho ngày hôm nay
    new_prescription.append("Oresol")
    return new_prescription
    
# Hệ thống chạy cấp thuốc cho ngày hôm nay
today_prescription = update_prescription(yesterday_prescription)
print("Đơn thuốc hôm qua:", yesterday_prescription)
print("Đơn thuốc hôm nay:", today_prescription)

# 1. Phân tích lỗi

# Tại sao dòng lệnh sau làm thay đổi cả yesterday_prescription?
# new_prescription = old_prescription
# -> Vì đây không phải là tạo bản sao mới.
# -> Cả hai biến cùng tham chiếu đến một List trong bộ nhớ.
# -> Khi thay đổi new_prescription thì old_prescription cũng bị thay đổi.

# Để tạo một bản sao độc lập của List có thể dùng những cách nào?
# -> Cách 1: new_prescription = old_prescription.copy()
# -> Cách 2: new_prescription = old_prescription[:]
# -> Cách 3: new_prescription = list(old_prescription)

# Tại sao lệnh sau không có tác dụng?
# new_prescription[0].replace("Panadol", "Paracetamol")
# -> Vì String là kiểu dữ liệu immutable (bất biến).
# -> replace() tạo ra một chuỗi mới nhưng không tự cập nhật lại phần tử trong List.

# Cần sửa lại cú pháp như thế nào để cập nhật phần tử ở index 0?
# -> new_prescription[0] = new_prescription[0].replace(
#        "Panadol",
#        "Paracetamol"
#    )

# Vì sao thuốc "Oresol" lại xuất hiện trong đơn thuốc hôm qua?
# -> Vì new_prescription và yesterday_prescription cùng trỏ đến
#    một List nên append() làm thay đổi dữ liệu của cả hai biến.


# 2. Sửa lỗi

# Danh sách thuốc ngày hôm qua (Lịch sử bệnh án cần giữ nguyên)
yesterday_prescription = ["Panadol", "Vitamin C", "Amoxicillin"]

# Hàm tạo và cập nhật đơn thuốc cho ngày mới
def update_prescription(old_prescription):
    # Tạo bản sao độc lập
    new_prescription = old_prescription.copy()

    # Đổi tên thuốc
    new_prescription[0] = new_prescription[0].replace(
        "Panadol",
        "Paracetamol"
    )

    # Thêm thuốc mới
    new_prescription.append("Oresol")

    return new_prescription

# Hệ thống chạy cấp thuốc cho ngày hôm nay
today_prescription = update_prescription(yesterday_prescription)

print("Đơn thuốc hôm qua:", yesterday_prescription)
print("Đơn thuốc hôm nay:", today_prescription)