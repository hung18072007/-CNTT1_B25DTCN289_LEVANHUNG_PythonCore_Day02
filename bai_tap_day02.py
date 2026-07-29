orders = [
    {"id": "DH01", "name": "iPhone 15 Pro Max", "price": 32000000},
    {"id": "DH02", "name": "Tai nghe AirPods Pro", "price": 5500000},
    {"id": "DH03", "name": "MacBook Pro M3 Max", "price": 65000000},
    {"id": "DH04", "name": "Chuot khong day", "price": 450000},
    {"id": "DH05", "name": "Samsung Galaxy S24", "price": 22000000}
]

tong_doanh_thu = 0
so_don_vip = 0
don_cao_nhat = orders[0]
don_thap_nhat = orders[0]
is_suspicious = False

for order in orders:
    gia = order["price"]
    
    tong_doanh_thu = tong_doanh_thu + gia
    
    if gia >= 15000000:
        so_don_vip = so_don_vip + 1
        
    if gia > don_cao_nhat["price"]:
        don_cao_nhat = order
        
    if gia < don_thap_nhat["price"]:
        don_thap_nhat = order
        
    if gia > 50000000:
        is_suspicious = True

print(f"Tong doanh thu: {tong_doanh_thu:,} VND")
print(f"So don hang VIP (>= 15tr): {so_don_vip} don")
print(f"Don hang gia tri CAO NHAT: {don_cao_nhat['id']} - {don_cao_nhat['name']} ({don_cao_nhat['price']:,} VND)")
print(f"Don hang gia tri THAP NHAT: {don_thap_nhat['id']} - {don_thap_nhat['name']} ({don_thap_nhat['price']:,} VND)")

if is_suspicious:
    print(f"CANH BAO RUI RO: Phat hien don {don_cao_nhat['id']} co gia tri {don_cao_nhat['price']:,} VND > 50tr!")

print(f"KET LUAN CAM CO: Co is_suspicious = {is_suspicious}")

students = [
    {"id": "SV01", "name": " Nguyen Van An ", "email": "an.nguyen@rikkei.edu.vn ", "phone": "0987654321"},
    {"id": "SV02", "name": "Tran Thi Bich ", "email": "bich_gmail.com", "phone": "0912345678 "},
    {"id": "SV03", "name": " Le Hoang Cuong", "email": "cuong@gmail.com", "phone": " 09876abcde"},
    {"id": "SV04", "name": "Pham Minh Dung", "email": "dung@gmail.com ", "phone": "0355667788 "}
]

for student in students:
    name = student["name"].strip()
    email = student["email"].strip()
    phone = student["phone"].strip()
    
    if "@" not in email:
        trang_thai = "KHONG HOP LE (Thieu @)"
    elif not phone.isdigit():
        trang_thai = "KHONG HOP LE (SDT chua chu)"
    else:
        trang_thai = "HO SO HOP LE"
        
    print(f"[{student['id']}] {name} | Email: {email} | SDT: {phone} -> {trang_thai}")