quantity_bill = int(input("Nhập số lượng hóa đơn trong ca: "))
max_bill = 0
min_bill = None
for num_bill in range(1, quantity_bill + 1):
    value_bill_n = int(input(f"Nhập giá trị hóa đơn thứ {num_bill}: "))
    if value_bill_n > max_bill:
        max_bill = value_bill_n
    if min_bill is None or value_bill_n < min_bill:
        min_bill = value_bill_n
        
print("--- Kết quả kiểm toán ---")
print(f"Hóa đơn có giá trị cao nhất là: {max_bill}")
print(f"Hóa đơn có giá trị thấp nhất là: {min_bill}")