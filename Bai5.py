
name = input("Nhập họ và tên bệnh nhân: ")
age = int(input("Nhập tuổi: "))
spo2_level = int(input("Nhập nồng độ oxy trong máu (SpO2 %): ")
heart_rate = int(input("Nhập nhịp tim (nhịp/phút): ")
bhyt = input("Có thẻ Bảo hiểm Y tế không? (yes/no): ")

print("--- KẾT QUẢ PHÂN LUỒNG ---")
if spo2_level < 90 or heart_rate > 120:
    print("Phân luồng y khoa: BÁO ĐỘNG ĐỎ (Cấp cứu khẩn)")
elif 90 <= spo2_level <= 95 or 100 <= heart_rate <= 120:
    print("Phân luồng y khoa: BÁO ĐỘNG VÀNG (Theo dõi sát)")
else:
    print("Phân luồng y khoa: XANH (Khám thường)")
base_fee = 500_000
if age < 6 or age >= 80:
    print("Viện phí tạm ứng: 0 VNĐ (Miễn phí)")
elif bhyt == "yes":
    print("Viện phí tạm ứng: 250,000 VNĐ (Giảm 50% do có BHYT)")
else:
    print("Viện phí tạm ứng: 500,000 VNĐ (Thu đủ)")

print("--- KẾT QUẢ PHÂN LUỒNG ---")
if spo2_level < 90 or heart_rate > 120:
    print("Phân luồng y khoa: BÁO ĐỘNG ĐỎ (Cấp cứu khẩn)")
elif 90 <= spo2_level <= 95 or 100 <= heart_rate <= 120:
    print("Phân luồng y khoa: BÁO ĐỘNG VÀNG (Theo dõi sát)")
else:
    print("Phân luồng y khoa: XANH (Khám thường)")
base_fee = 500_000
if age < 6 or age >= 80:
    print("Viện phí tạm ứng: 0 VNĐ (Miễn phí)")
elif bhyt == "yes":
    print("Viện phí tạm ứng: 250,000 VNĐ (Giảm 50% do có BHYT)")
else:
    print("Viện phí tạm ứng: 500,000 VNĐ (Thu đủ)")