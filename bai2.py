# Danh sách thuốc ngày hôm qua
yesterday_prescription = ["Panadol", "Vitamin C", "Amoxicillin"]

# Hàm xử lý đơn thuốc ngày hôm nay
def update_prescription(old_prescription):
    # Tạo bản sao độc lập để không ảnh hưởng dữ liệu gốc
    new_prescription = old_prescription.copy()

    # Đổi tên thuốc ở vị trí 0
    new_prescription[0] = new_prescription[0].replace("Panadol", "Paracetamol")

    # Thêm thuốc mới
    new_prescription.append("Oresol")

    return new_prescription


# Chạy hệ thống
today_prescription = update_prescription(yesterday_prescription)

print("Đơn thuốc hôm qua:", yesterday_prescription)
print("Đơn thuốc hôm nay:", today_prescription)