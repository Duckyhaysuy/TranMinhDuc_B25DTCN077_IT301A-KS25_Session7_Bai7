import sys
import lac_xu

# Các thông báo lỗi để một chỗ cho dễ sửa theo đề
MSG_BAD_CODE = "Mã người dùng không hợp lệ (0-999999)."
MSG_BAD_MENU = "Lựa chọn không hợp lệ."


def show_menu():
    print("===== SHOPEE - MINIGAME LẮC XU =====")
    print("1. Ghi lượt tham gia")
    print("2. Danh sách người chơi")
    print("3. Số lượt của một người")
    print("4. Đo so sánh hai giải pháp")
    print("5. Thoát")


def input_code():
    """Nhập mã người dùng. Trả None và báo lỗi nếu nhập sai."""
    code = lac_xu.parse_code(input("Mã người dùng: "))
    if code is None:
        print(MSG_BAD_CODE)
    return code


def record_turn(turns):
    code = input_code()
    if code is None:
        return
    lac_xu.add_turn(turns, code)
    print(f"Đã ghi lượt của {lac_xu.format_code(code)}. Tổng {len(turns)} lượt.")


def show_players(turns):
    print("1. Giải pháp 1  2. Giải pháp 2")
    choice = input("Chọn giải pháp: ").strip()
    if choice == "1":
        players = lac_xu.unique_v1(turns)
    elif choice == "2":
        players = lac_xu.unique_v2(turns)
    else:
        print(MSG_BAD_MENU)
        return
    # Chỉ in 10 mã đầu
    first_codes = ", ".join(lac_xu.format_code(code) for code in players[:10])
    print(f"{len(players)} người chơi: {first_codes}")


def show_turn_count(turns):
    code = input_code()
    if code is None:
        return
    total = lac_xu.count_turns(turns, code)
    print(f"Người dùng {lac_xu.format_code(code)} có {total} lượt.")


def compare_solutions():
    print("n | giải pháp 1 (ms) | giải pháp 2 (ms)")
    for n in (2000, 4000, 8000):
        big_turns = lac_xu.make_big_turns(n)  # không đụng tới dữ liệu thật
        time_v1 = lac_xu.measure_ms(lac_xu.unique_v1, big_turns)
        time_v2 = lac_xu.measure_ms(lac_xu.unique_v2, big_turns)
        print(f"{n} | {time_v1:.1f} | {time_v2:.1f}")


def main():
    turns = lac_xu.make_turns()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()
        if choice == "1":
            record_turn(turns)
        elif choice == "2":
            show_players(turns)
        elif choice == "3":
            show_turn_count(turns)
        elif choice == "4":
            compare_solutions()
        elif choice == "5":
            print("Tạm biệt!")
            break
        else:
            print(MSG_BAD_MENU)
        print()


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    try:
        main()
    except (EOFError, KeyboardInterrupt):
        print("\nTạm biệt!")
