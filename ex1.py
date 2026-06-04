parking_lot = []
next_id = 1

while True:
    print("\nQUẢN LÝ BÃI XE - SMART PARKING")
    print("1. Check-in (Đăng ký xe vào)")
    print("2. Báo cáo danh sách xe")
    print("3. Tìm kiếm xe")
    print("4. Check-out (Xe ra + tính phí)")
    print("5. Thoát")

    choice = input("Nhập lựa chọn (1-5): ")

    if choice.isdigit():
        choice = int(choice)
    else:
        print("[Lỗi]: Vui lòng nhập số!")
        continue

    match choice:

        case 1:
            plate = input("Nhập biển số xe: ").strip()

            if plate == "":
                print("[Lỗi]: Biển số không được để trống!")
                continue

            # kiểm tra trùng biển số
            exist = False
            for car in parking_lot:
                if car["plate"] == plate:
                    exist = True
                    break

            if exist:
                print("[ERR-01]: Xe với biển số này đã tồn tại trong bãi!")
                continue

            type_car = input("Loại xe (1: Xe máy, 2: Ô tô): ")
            if type_car.isdigit():
                type_car = int(type_car)
            else:
                print("[ERR-02]: Loại xe không hợp lệ!")
                continue

            if type_car not in [1, 2]:
                print("[ERR-02]: Loại xe không hợp lệ (1: Xe máy, 2: Ô tô)!")
                continue

            entry_time = input("Giờ vào: ")
            if entry_time.isdigit():
                entry_time = int(entry_time)
            else:
                print("[Lỗi]: Giờ không hợp lệ!")
                continue

            car = {
                "id": next_id,
                "plate": plate,
                "type": type_car,
                "entry_time": entry_time
            }

            parking_lot.append(car)
            next_id += 1

            print("[Thành công]: Check-in hoàn tất!")

        case 2:
            if len(parking_lot) == 0:
                print("[Thông báo]: Bãi xe hiện đang trống!")
                continue

            print("\nID   | Biển số xe   | Loại xe | Giờ vào")
            print("------------------------------------------")

            for car in parking_lot:
                loai = "Xe máy" if car["type"] == 1 else "Ô tô"
                print(f"{car['id']:<4} | {car['plate']:<12} | {loai:<7} | {car['entry_time']}")

        case 3:
            plate = input("Nhập biển số xe cần tìm: ").strip()

            found = None
            for car in parking_lot:
                if car["plate"] == plate:
                    found = car
                    break

            if found is None:
                print(f"[Lỗi]: Không tìm thấy biển số {plate} trong hệ thống!")
            else:
                print("Thông tin xe:")
                print(found)

        case 4:
            plate = input("Nhập biển số xe cần ra: ").strip()

            found = None
            for car in parking_lot:
                if car["plate"] == plate:
                    found = car
                    break

            if found is None:
                print(f"[Lỗi]: Không tìm thấy biển số {plate} trong hệ thống!")
                continue

            exit_time = input("Nhập giờ ra: ")
            if exit_time.isdigit():
                exit_time = int(exit_time)
            else:
                print("[Lỗi]: Giờ không hợp lệ!")
                continue

            if exit_time < found["entry_time"]:
                print("[Lỗi]: Giờ ra phải sau hoặc bằng giờ vào!")
                continue

            hours = exit_time - found["entry_time"]

            if found["type"] == 1:
                fee = hours * 5000
            else:
                fee = hours * 20000

            parking_lot.remove(found)

            print(f"Tổng phí phải trả: {fee} VND")
            print(f"[Thành công]: Đã xóa xe ID {found['id']}")

        case 5:
            print("Thoát chương trình...")
            break

        case _:
            print("[Lỗi]: Chức năng không hợp lệ!")