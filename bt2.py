# Chi nhánh 1
# Nhập:
#   30
#   25
#   28
# Chương trình cộng:
#   0 + 30 = 30
#   30 + 25 = 55
#   55 + 28 = 83
# In ra:
# Chi nhánh 1: 83 học viên
# -> Đúng.

# Sang Chi nhánh 2
# Lúc này nhiều người nghĩ chương trình sẽ quay lại:
# total_students = 0
# Nhưng thực tế không có.
# Biến vẫn đang là:
#   83
# nên chương trình cộng tiếp:
#   83 + 20 = 103
#   103 + 22 = 125
#   125 + 18 = 143
# Nên hệ thống in:
# Chi nhánh 2: 143 học viên
# Trong khi đúng phải là:
#   20 + 22 + 18 = 60

# Chi nhánh 3 cũng bị tương tự
# Biến đang là:
#   143
# rồi cộng tiếp:
#   143 + 35 + 32 + 30
# nên thành:
#   240

branch_count = int(input( "Nhập sổ lượng chi nhánh: "))
class_count = int(input( "Nhập số lớp học của moi chi nhanh: "))

for branch in range(1, branch_count + 1):
    print(f"\nChi nhanh {branch}")
    total_students = 0

    for classroom in range(1, class_count + 1):
        student_count = int( input(f"Nhập so học viên lop {classroom}: "))
        total_students += student_count

    print(f"Chi nhánh {branch}: {total_students} học viên")