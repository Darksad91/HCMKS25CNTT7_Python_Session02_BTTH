ten = input("Nhập tên bệnh nhân: ")
nam_sinh = int(input("Nhập năm sinh: "))
ngay_benh = int(input("Nhập số ngày bị bệnh: "))
nhiet_do = float(input("Nhập nhiệt độ cơ thể (°C): "))
chi_phi = float(input("Nhập chi phí khám: "))

hop_le = True

if len(ten.strip()) == 0:
    print("Tên không hợp lệ")
    hop_le = False
elif nam_sinh < 1900 or nam_sinh > 2026:
    print("Năm sinh không hợp lệ")
    hop_le = False
elif ngay_benh < 0:
    print("Số ngày bệnh không hợp lệ")
    hop_le = False
elif nhiet_do < 30 or nhiet_do > 45:
    print("Nhiệt độ không hợp lệ")
    hop_le = False
elif chi_phi <= 0:
    print("Chi phí khám không hợp lệ")
    hop_le = False

if hop_le:
    tuoi = 2026 - nam_sinh
    phu_phi = chi_phi * 0.1
    tong_chi_phi = chi_phi + phu_phi

    if nhiet_do > 38 and ngay_benh > 3:
        tinh_trang = "Nguy hiểm"
    elif nhiet_do > 38:
        tinh_trang = "Sốt cao"
    elif nhiet_do > 37.5:
        tinh_trang = "Sốt nhẹ"
    else:
        tinh_trang = "Bình thường"

    if tinh_trang == "Nguy hiểm":
        if tuoi > 60:
            muc_uu_tien = "Cấp cứu"
        else:
            muc_uu_tien = "Ưu tiên cao"
    else:
        muc_uu_tien = "Bình thường"

    muc_chi_phi = "Cao" if tong_chi_phi > 500000 else "Thấp"

    print("\n--- KẾT QUẢ ---")
    print(f"Tên: {ten}")
    print(f"Tuổi: {tuoi}")
    print(f"Nhiệt độ: {nhiet_do} °C")
    print(f"Số ngày bệnh: {ngay_benh}")
    print(f"\nTình trạng: {tinh_trang}")
    print(f"Mức độ ưu tiên: {muc_uu_tien}")
    print(f"\nTổng chi phí: {tong_chi_phi} VND")
    print(f"Mức chi phí: {muc_chi_phi}")