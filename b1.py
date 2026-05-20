total_bill = int(input("Nhập tổng tiền hóa đơn ban đầu: "))
if total_bill >= 500000:
    discount_money = total_bill * 0.1
else:
    discount_money = 0
final_payment = total_bill - discount_money

print("\n--- HÓA ĐƠN THANH TOÁN RIKKEI STORE ---")
print(f"Số tiền được giảm giá: {int(discount_money)} VND")
print(f"Tổng tiền khách phải trả: {int(final_payment)} VND")