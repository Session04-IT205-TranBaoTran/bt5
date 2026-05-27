total_revenue = 0
total_invoices = 0
large_invoices = 0

while True:
    choice = input("Bạn có muốn nhập hóa đơn không? (Nhập 'K' hoặc 'k' để dừng, phím bất kỳ để tiếp tục): ")
    if choice.lower() == 'k':
        break
        
    invoice_value = int(input("Nhập giá trị hóa đơn (VND): "))
    
    total_revenue += invoice_value
    total_invoices += 1
    if invoice_value >= 1000000:
        large_invoices += 1

print("\n--- BÁO CÁO TỔNG KẾT DOANH THU CA ---")
print(f"Tổng doanh thu: {total_revenue:,} VND")
print(f"Tổng số hóa đơn đã phục vụ: {total_invoices}")

if total_invoices > 0:
    percentage = (large_invoices / total_invoices) * 100
    print(f"Tỷ lệ hóa đơn lớn (>= 1,000,000 VND): {percentage:.2f}%")
else:
    print("Tỷ lệ hóa đơn lớn (>= 1,000,000 VND): 0.00% (Chưa có hóa đơn nào được nhập)")