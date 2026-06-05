import sys

parking_lot = [
    {"id": 1, "plate": "29A-12345", "type": 1, "entry_time": 8},
    {"id": 2, "plate": "30B-99999", "type": 2, "entry_time": 9}
]
next_id = 3
PRICE_MOTO = 5000
PRICE_CAR = 15000

while True:
    print("\n==============================================")
    print("        QUẢN LÝ BÃI XE - SMART PARKING        ")
    print("==============================================")
    print("   1. Check-in (Đăng ký xe vào)")
    print("   2. Báo cáo tồn kho")
    print("   3. Tìm kiếm xe")
    print("   4. Check-out (Tính phí ra bãi)")
    print("   5. Thoát chương trình")
    print("==============================================")

    choice_str = input("Nhập lựa chọn của bạn (1-5): ").strip()

    if choice_str == "" or not choice_str.isdigit():
        print("[ERR-05]: Lựa chọn không hợp lệ. Vui lòng nhập từ 1-5!")
        continue

    choice = int(choice_str)
    if choice < 1 or choice > 5:
        print("[ERR-05]: Lựa chọn không hợp lệ. Vui lòng nhập từ 1-5!")
        continue

    match choice:
        case 1:
            print("\n--- CHECK-IN (ĐĂNG KÝ XE VÀO) ---")
            plate = input("Nhập biển số xe: ").strip().upper()
            if not plate:
                print("[Lỗi]: Biển số xe không được để trống!")
                continue

            is_duplicate = False
            for vehicle in parking_lot:
                if vehicle['plate'] == plate:
                    is_duplicate = True
                    break
            if is_duplicate:
                print(f"[ERR-01]: Biển số {plate} đã tồn tại trong bãi xe!")
                continue

            print("Chọn loại xe:\n1. Xe máy\n2. Ô tô")
            vehicle_type_input = input("Nhập lựa chọn (1 hoặc 2): ").strip()
            if vehicle_type_input not in ["1", "2"]:
                print("[ERR-02]: Loại xe không hợp lệ! Chỉ chấp nhận 1 hoặc 2.")
                continue
            vehicle_type = int(vehicle_type_input)

            entry_time_input = input("Nhập giờ vào (0-23): ").strip()
            if not entry_time_input.isdigit():
                print("[Lỗi]: Giờ vào phải là một số nguyên!")
                continue
            entry_time = int(entry_time_input)
            if entry_time < 0 or entry_time > 23:
                print("[Lỗi]: Giờ vào phải nằm trong khoảng từ 0 đến 23!")
                continue

            new_vehicle = {
                'id': next_id,
                'plate': plate,
                'type': vehicle_type,
                'entry_time': entry_time
            }
            parking_lot.append(new_vehicle)
            print(f"[Thành công]: Đã đăng ký xe {plate} vào bãi (ID: {next_id})!")
            next_id += 1

        case 2:
            print("\n------- BÁO CÁO TỒN KHO ----------")
            if not parking_lot:
                print("[Thông báo]: Bãi xe hiện đang trống - Không có phương tiện nào.")
            else:
                print("-" * 65)
                print(f"{'ID':<8} | {'Biển số':<18} | {'Loại xe':<15} | {'Giờ vào':<8}")
                print("-" * 65)
                for vehicle in parking_lot:
                    vehicle_type_str = "Xe máy" if vehicle["type"] == 1 else "Ô tô"
                    print(f"{vehicle['id']:<8} | {vehicle['plate']:<18} | {vehicle_type_str:<15} | {str(vehicle['entry_time']) + 'h':<8}")
                print("-" * 65)
                print(f"Tổng cộng: {len(parking_lot)} phương tiện đang đỗ.")

        case 3:
            print("\n------- TÌM KIẾM XE ----------")
            if not parking_lot:
                print("[ERR-04]: Bãi xe đang trống. Không có dữ liệu để tìm kiếm.")
                continue

            search_plate = input("Nhập biển số cần tìm: ").strip().upper()
            if not search_plate:
                print("[Lỗi]: Nội dung tìm kiếm không được để trống.")
                continue

            results = [v for v in parking_lot if search_plate in v['plate']]
            if not results:
                print(f"[ERR-04]: Không tìm thấy biển số chứa '{search_plate}' trong hệ thống!")
            elif len(results) == 1:
                v = results[0]
                print("\n[ĐÃ TÌM THẤY PHƯƠNG TIỆN]:")
                print(f"  + Mã số định danh : {v['id']}")
                print(f"  + Biển kiểm soát  : {v['plate']}")
                print(f"  + Loại phương tiện: {'Xe máy' if v['type'] == 1 else 'Ô tô'}")
                print(f"  + Thời điểm vào   : {v['entry_time']} giờ")
            else:
                print(f"\n[Tìm thấy {len(results)} kết quả phù hợp]:")
                print("-" * 65)
                print(f"{'Mã Số':<8} | {'Biển Số Xe':<18} | {'Loại Xe':<15} | {'Giờ Vào':<8}")
                print("-" * 65)
                for v in results:
                    type_name = "Xe máy" if v['type'] == 1 else "Ô tô"
                    print(f"{v['id']:<8} | {v['plate']:<18} | {type_name:<15} | {str(v['entry_time']) + 'h':<8}")
                print("-" * 65)

        case 4:
            print("\n ----------- CHECK-OUT & TÍNH PHÍ ---------------- ")
            if not parking_lot:
                print("[ERR-04]: Bãi xe trống. Không có xe để check-out.")
                continue

            checkout_plate = input("Nhập biển số xe ra: ").strip().upper()
            target_index = -1
            for i in range(len(parking_lot)):
                if parking_lot[i]['plate'] == checkout_plate:
                    target_index = i
                    break

            if target_index == -1:
                print(f"[ERR-04]: Không tìm thấy biển số {checkout_plate} trong hệ thống!")
                continue

            target_vehicle = parking_lot[target_index]

            exit_input = input(f"Nhập giờ ra (0-24) - Giờ vào {target_vehicle['entry_time']}h: ").strip()
            if not exit_input.isdigit():
                print("[Lỗi]: Dữ liệu giờ ra không hợp lệ!")
                continue
            exit_time = int(exit_input)
            if exit_time < 0 or exit_time > 24:
                print("[Lỗi]: Giờ ra không hợp lệ (Chỉ chấp nhận từ 0 đến 24)!")
                continue
            if exit_time < target_vehicle['entry_time']:
                print("[ERR-03]: Giờ ra phải sau hoặc bằng giờ vào!")
                continue

            duration = exit_time - target_vehicle['entry_time']
            if duration == 0:
                duration = 1

            price_per_hour = PRICE_MOTO if target_vehicle['type'] == 1 else PRICE_CAR
            fee = duration * price_per_hour

            print("\n" + "*" * 40)
            print("             HÓA ĐƠN BÃI XE")
            print("*" * 40)
            print(f" Biển số: {target_vehicle['plate']}")
            print(f" Loại xe: {'Xe máy' if target_vehicle['type'] == 1 else 'Ô tô'}")
            print(f" Giờ vào: {target_vehicle['entry_time']}h")
            print(f" Giờ ra : {exit_time}h")
            print(f" Thời gian gửi: {duration} giờ")
            print(f" Đơn giá: {price_per_hour:,} VNĐ/h")
            print("-" * 40)
            print(f" TỔNG PHÍ: {fee:,} VNĐ")
            print("*" * 40)

            parking_lot.pop(target_index)
            print("[Thành công]: Xe đã thanh toán và rời bãi.")

        case 5:
            print("\nKết thúc chương trình. Tạm biệt!")
            sys.exit()