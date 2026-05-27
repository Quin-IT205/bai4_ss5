branch_count = int(input("Nhập số lượng chi nhánh: "));
class_count = 2;
if branch_count <= 0:
    print("Lỗi số lg chi nhánh không hợp lệ");
else:
    for branch in range(1, branch_count + 1):
        print(f"Chi nhánh {branch}");
        for class_ in range(1, class_count + 1):
            while True:
                students = int(input(f"Nhập số học viên đi học của lớp {class_}: "));
                if (students < 0):
                    print("Số học viên không hợp lệ. Nhập lại");
                    break;
                elif (students == 0):
                    print("Lớp vắng toàn bộ. Bỏ qua kiểm tra trạng thái");
                    break;
                elif (students < 20):
                    print("Lớp cần được nhắc nhở theo dõi");
                    break;
                else:
                    print("Lớp học ổn định");
                    break;
# 1. PHÂN TÍCH INPUT / OUTPUT:
# - Input (Dữ liệu đầu vào):
#   + branch_count: Số lượng chi nhánh cần quản lý (Kiểu số nguyên - int).
#   + class_count: Số lượng lớp học cố định mỗi chi nhánh, mặc định = 2 (Kiểu số nguyên - int).
#   + students: Số học viên đi học của từng lớp (Kiểu số nguyên - int, nhập lặp lại nếu cần).
# - Output (Dữ liệu đầu ra):
#   + Thông báo lỗi nếu số lượng chi nhánh nhập vào không hợp lệ (<= 0).
#   + Trạng thái của từng lớp học dựa trên số học viên:
#     * < 0: Báo lỗi không hợp lệ.
#     * = 0: Báo lớp vắng toàn bộ, bỏ qua kiểm tra.
#     * < 20: Báo lớp cần nhắc nhở theo dõi.
#     * >= 20: Báo lớp học ổn định.
# 2. ĐỀ XUẤT GIẢI PHÁP:
# - Kiểm tra điều kiện đầu vào của 'branch_count' (phải > 0).
# - Sử dụng vòng lặp 'for' thứ nhất để duyệt qua từng chi nhánh (từ 1 đến branch_count).
# - Sử dụng vòng lặp 'for' thứ hai lồng bên trong để duyệt qua từng lớp học (từ 1 đến class_count).
# - Với mỗi lớp, sử dụng vòng lặp vô tận 'while True' kết hợp các cấu trúc rẽ nhánh 'if-elif-else':
#   + Kiểm tra các phân khúc số lượng học viên để in ra thông báo tương ứng.
#   + Sử dụng lệnh 'break' sau mỗi trường hợp để thoát khỏi vòng lặp xử lý của lớp hiện tại.