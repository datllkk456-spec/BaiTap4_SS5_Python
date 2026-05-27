# Nhập số lượng chi nhánh

# Lặp qua từng chi nhánh
#     In tên chi nhánh

#     Lặp qua 2 lớp học
#         Lặp đến khi nhập hợp lệ
#             Nhập số học viên đi học

#             Nếu số học viên < 0
#                 Báo lỗi
#                 Nhập lại

#             Nếu số học viên == 0
#                 In thông báo lớp vắng toàn bộ
#                 Bỏ qua đánh giá lớp
#                 Thoát vòng lặp nhập

#             Nếu số học viên hợp lệ
#                 Nếu >= 20
#                     In lớp học ổn định
#                 Ngược lại
#                     In lớp cần được nhắc nhở theo dõi

#                 Thoát vòng lặp nhập


# Nhập số lượng chi nhánh
branch_count = int(input("Nhập số lượng chi nhánh: "))

# Duyệt qua từng chi nhánh
for branch_index in range(1, branch_count + 1):

    print(f"Chi nhánh {branch_index}:")
    
    # Mỗi chi nhánh có 2 lớp
    for class_index in range(1, 3):
        while True:
            # Nhập số học viên đi học
            student_count = int(input(f"Nhập số học viên đi học của lớp {class_index}: "));

            # Edge Case 1: Số âm
            if (student_count < 0):
                print("Số học viên không hợp lệ. Vui lòng nhập lại.");
                continue;

            # Edge Case 2: Vắng toàn bộ
            if (student_count == 0):
                print("Lớp vắng toàn bộ. Bỏ qua kiểm tra trạng thái.");
                break;

            # Đánh giá trạng thái lớp học
            if (student_count >= 20):
                print(f"Chi nhánh {branch_index} - Lớp {class_index}: ""Lớp học ổn định");
            else:
                print(f"Chi nhánh {branch_index} - Lớp {class_index}: ""Lớp cần được nhắc nhở theo dõi");

            # Thoát vòng lặp nhập hợp lệ
            break;