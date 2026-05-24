total_employees = int(input("Nhập số lượng nhân viên: "))
text = ""
for emp in range(total_employees):
    name = input("Nhập tên nhân viên: ")
    day_work = int(input("Nhập số ngày làm: "))
    if day_work < 0 or day_work > 22:
        print("Dữ liệu không hợp lệ")
        continue
    elif day_work >= 18:
        text = "Làm việc chăm chỉ"
    elif day_work == 0:
        text = "Nhân viên nghỉ toàn bộ tháng"
    elif day_work < 10:
        text = "Làm việc ít"
    else: 
        text = "Làm bình thường"

    if not (day_work == 0):
        for Dung in range(day_work, day_work + 1):
            for j in range(0,1):
                print(f"{name}: " + "*" * Dung)

    print(f"{text}\n")