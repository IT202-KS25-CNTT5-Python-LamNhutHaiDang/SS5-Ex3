# Nhập số lượng phòng học
number_of_rooms = int(input("Nhập số lượng phòng học: "))

# Kiểm tra số lượng phòng hợp lệ
if number_of_rooms <= 0:
    print("Số lượng phòng học không hợp lệ")

else:

    # Duyệt từng phòng học
    for room in range(number_of_rooms):

        print(f"\n--- Phòng {room + 1} ---")

        # Nhập số hàng ghế
        rows = int(input("Nhập số hàng ghế: "))

        # Nhập số ghế mỗi hàng
        seats = int(input("Nhập số ghế mỗi hàng: "))

        # Kiểm tra dữ liệu không hợp lệ
        if rows <= 0 or seats <= 0:
            print("Dữ liệu phòng học không hợp lệ. Bỏ qua phòng này")
            continue

        # Kiểm tra phòng quá lớn
        if rows > 10 or seats > 10:
            print("Phòng quá lớn. Dừng nhập dữ liệu")
            break

        # In sơ đồ chỗ ngồi
        print(f"\nSơ đồ phòng {room + 1}:")

        # Nested loop để in dấu *
        for i in range(rows):

            for j in range(seats):
                print("*", end="")

            print()