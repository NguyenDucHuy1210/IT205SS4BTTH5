count_bill = 0
count_big_bill = 0
sum = 0

while True:
    confirm = input("Có muốn nhập tiếp không ? (C/K): ")
    if confirm.strip().upper() == "K":
        print("Đã thoát!")
        break
    bill = int(input(f"Khách hàng {count_bill + 1} - Nhập giá trị hóa đơn: "))
    sum += bill
    if bill >= 1000000:
        count_big_bill += 1
   
    count_bill += 1
    
if count_bill > 0:
    percent_big_bill = (count_big_bill / count_bill) * 100
    print("=== BÁO CÁO DOANH THU CUỐI NGÀY ===")
    print(f"Tổng số hóa đơn đã xử lí: {count_bill}")
    print(f"Tổng doanh thu: {sum}")
    print(f"Số hóa đơn lớn (>= 1000000 VND): {count_big_bill}")
    print(f"Tỷ lệ hóa đơn lớn đạt: {percent_big_bill:.2f}% trên tổng đơn hàng")
    