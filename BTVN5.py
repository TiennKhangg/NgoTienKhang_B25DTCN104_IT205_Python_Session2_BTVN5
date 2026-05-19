full_name = str(input("Nhập họ và tên BN: "))
age = int(input("Nhập tuổi BN: "))
oxy = int(input("Nhập nồng độ oxy trong máu: "))
heart_rate = int(input("Nhập nhịp tim BN: "))
check_BHYT = str(input("Có thẻ bảo hiểm y tế không? (yes hoặc no): "))

if(check_BHYT != "yes" and check_BHYT != "yes" or check_BHYT != "no"):
    print(f"Lỗi nhập liệu")
else:
    if(oxy < 90 or heart_rate > 120):
        print(f"Báo động ĐỎ (Cần cứu khẩn)")
    elif(oxy > 90 or (heart_rate > 100 and heart_rate < 120 )):
        print(f"Báo động VÀNG (Theo dõi sát)")
    else:
        print(f"Xanh(Khám thường)")

if(age < 6 or age >= 80):
    price = 0
elif check_BHYT == "Yes":
    price = 250.000
    print(f"Giảm 50%")
else:
    price = 500.000
    print(f"Thu 100%")

print("Phiếu khám bệnh điện tử")
print(f"Họ và tên BN: {full_name}")
print(f"Tuổi BN: {age}")
print(f"Nồng độ oxy: {oxy}")
print(f"Nhịp tim BN: {heart_rate}")
print(f"Thẻ BHYT: {check_BHYT}")
print(f"Viện phí : {price} VNĐ")