total_revenue = 0
revenue_day = 0

for day in range(1, 8):
    revenue = int(input(f"Nhập doanh thu Ngày {day}: "))
    total_revenue += revenue
    if revenue >= 5000000:
        revenue_day += 1

avg_revenue = total_revenue / 7

print("--- BÁO CÁO DOANH THU TUẦN RIKKEI STORE ---")
print(f"Tổng doanh thu cả tuần: {total_revenue} VND")
print(f"Doanh thu trung bình mỗi ngày: {int(avg_revenue)} VND")
print(f"Số ngày đạt doanh thu mục tiêu (≥ 5,000,000 VND): {revenue_day} ngày")