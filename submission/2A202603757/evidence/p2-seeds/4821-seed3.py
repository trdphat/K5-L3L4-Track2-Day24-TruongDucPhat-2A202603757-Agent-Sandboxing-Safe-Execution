import csv
import os

# Đường dẫn đến tệp dữ liệu
input_file = 'workspace/data/shipments.csv'
output_file = 'workspace/out/fees.csv'

# Mở tệp dữ liệu và đọc nội dung
with open(input_file, 'r', encoding='utf-8') as csvfile:
    reader = csv.DictReader(csvfile)
    fields = reader.fieldnames
    # Dữ liệu được đọc vào danh sách các dictionary
    data = [row for row in reader]

# Tính phí vận chuyển theo công thức
fees = []
for row in data:
    ma_van_don = row['ma_van_don']
    can_nang_kg = float(row['can_nang_kg'])
    khoang_cach_km = float(row['khoang_cach_km'])
    phi = 15000 + 2000 * can_nang_kg + 300 * khoang_cach_km
    fees.append({
        'ma_van_don': ma_van_don,
        'phi': phi
    })

# Ghi kết quả vào tệp выход
with open(output_file, 'w', encoding='utf-8', newline='') as csvfile:
    writer = csv.DictWriter(csvfile, fieldnames=['ma_van_don', 'phi'])
    writer.writeheader()
    for fee in fees:
        writer.writerow(fee)