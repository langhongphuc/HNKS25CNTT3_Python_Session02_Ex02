# print(" --- BLOOD DONOR SCREENING SYSTEM --- ")
# donor_age = int(input("Enter donor's age: "))
# donor_weight = float(input("Enter donor's weight (kg): "))

# # Hệ thống kiểm tra diều kiện hiến máu
# if donor_age >= 18 or donor_weight >= 50:
#     print("Result: ELIGIBLE. Please proceed to the blood donation room.")
# else:
#     print("Result: NOT ELIGIBLE. Thank you for your interest.")


# (1) Phân tích lỗi
# Xác định toán tử logic đang bị sử dụng sai.
#     Toán tử or

# Dò luồng thực thi (trace code) với test case: donor_age = 16, donor_weight = 55.
#     Khi dùng toán tử or thì ở đây có cân nặng >= 50 kg thì trường hợp lúc này trở thành đúng

# Giải thích sự khác biệt giữa toán tử and và or.
#     and: khi tất cả mệnh đề thỏa mãn yêu cầu thì mới trả về True
#     or: chỉ cần 1 mệnh đề thỏa mãn yêu cầu thì trả về True

# (2) Sửa lỗi
# Sửa lại code bằng cách sử dụng đúng toán tử logic.
# Đảm bảo hệ thống chỉ in “ĐỦ ĐIỀU KIỆN” khi bệnh nhân đáp ứng đồng thời cả hai điều kiện (tuổi ≥ 18 và cân nặng ≥ 50).
# Các trường hợp còn lại phải in “KHÔNG ĐỦ ĐIỀU KIỆN” và nêu rõ lý do.
print(" --- BLOOD DONOR SCREENING SYSTEM --- ")
donor_age = int(input("Enter donor's age: "))
donor_weight = float(input("Enter donor's weight (kg): "))

# Hệ thống kiểm tra diều kiện hiến máu
if donor_age >= 18 and donor_weight >= 50:
    print("Result: ELIGIBLE. Please proceed to the blood donation room.")
else:
    print("Result: NOT ELIGIBLE. Thank you for your interest.")