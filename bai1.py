# 1. Tại sao lệnh strip() và title() không làm thay đổi biến raw_diagnosis?
# Trong Python, kiểu dữ liệu chuỗi (String) có tính chất bất biến (Immutable). Điều này có nghĩa 
# là một khi chuỗi đã được tạo ra, không thể thay đổi nội dung của nó tại vùng nhớ ban đầu. Các 
# phương thức xử lý chuỗi như strip(), title(), hay upper() khi được gọi sẽ không can thiệp vào chuỗi 
# gốc mà thực chất sẽ tạo ra và trả về một chuỗi mới đã được xử lý. Vì đoạn code cũ không lưu lại chuỗi 
# mới này, nên biến raw_diagnosis vẫn giữ nguyên giá trị rác ban đầu.

# 2. Cú pháp gán biến đúng
# Để các hàm phát huy tác dụng, ta cần gán lại kết quả (chuỗi mới) vào chính biến đó, hoặc tạo một biến mới,
# có thể gộp chung (chaining) các hàm lại cho gọn: raw_diagnosis = raw_diagnosis.strip().title()

# 3. Phương thức extend() hoạt động ra sao và tại sao chữ bị "vỡ vụn"?
# Hàm extend() của List được thiết kế để nhận đầu vào là một đối tượng có thể lặp (Iterable), ví dụ 
# như một List khác, một Tuple, hoặc String. Nó sẽ duyệt qua từng phần tử bên trong đối tượng đó và 
# ném lần lượt vào danh sách hiện tại. Vì String trong Python là một tập hợp các ký tự, nên khi 
# truyền chuỗi "  viEm phE QUan  " vào extend(), Python sẽ cắt chuỗi đó ra thành từng ký tự 
# rời rạc (' ', 'v', 'i', 'E',...) và thêm từng ký tự một vào bệnh án.

# 4. Khắc phục lỗi "vỡ vụn" bằng phương thức nào?
# Để thêm nguyên vẹn một đối tượng vào cuối danh sách dưới dạng một phần tử 
# duy nhất, ta phải sử dụng phương thức append().



patient_diagnoses = ["Sốt Xuất Huyết"]


def add_diagnosis(raw_diagnosis, current_list):
    cleaned_diagnosis = raw_diagnosis.strip().title()
    
    current_list.append(cleaned_diagnosis)
    
    return current_list

new_diagnosis = "  viEm phE QUan  "

updated_diagnoses = add_diagnosis(new_diagnosis, patient_diagnoses)

print("Hồ sơ bệnh án (Các chẩn đoán):", updated_diagnoses)