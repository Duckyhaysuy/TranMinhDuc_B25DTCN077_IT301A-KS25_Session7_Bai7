import os
import subprocess
import sys

import lac_xu

FOLDER = os.path.dirname(os.path.abspath(__file__))
SOLUTIONS = (lac_xu.unique_v1, lac_xu.unique_v2)


def check_sample():
    """Bẫy 1: giữ thứ tự lượt đầu, mỗi người một lần."""
    expected = [100245, 532001, 777777, 3, 888120]
    return all(f(lac_xu.make_turns()) == expected for f in SOLUTIONS)


def check_boundary():
    """Bẫy 2: mã 0 và 999999."""
    turns = [999999, 0, 999999, 0, 3]
    ok_unique = all(f(turns) == [999999, 0, 3] for f in SOLUTIONS)
    return ok_unique and lac_xu.format_code(3) == "000003"


def check_empty():
    """Bẫy 3: danh sách rỗng."""
    return all(f([]) == [] for f in SOLUTIONS)


def check_not_changed():
    """Không làm đổi danh sách lượt."""
    for func in SOLUTIONS:
        turns = lac_xu.make_turns()
        func(turns)
        if turns != lac_xu.make_turns():
            return False
    return True


def check_speed():
    """Bẫy 4: 300.000 lượt trong 1 giây."""
    turns = lac_xu.make_big_turns(300000)
    return lac_xu.measure_ms(lac_xu.unique_v2, turns) < 1000


def check_input():
    """Bẫy 5: đọc mã đúng và sai."""
    good = [("0", 0), ("000003", 3), ("999999", 999999)]
    bad = ["1000000", "abc", "12a", "-1", "", "   ", "1.5", "²"]
    return (all(lac_xu.parse_code(text) == code for text, code in good)
            and all(lac_xu.parse_code(text) is None for text in bad))


def check_main():
    """Chạy main.py, gõ một loạt lựa chọn có cả dữ liệu sai."""
    keys = ["2", "1", "2", "2", "1", "000999", "3", "000999",
            "1", "1000000", "1", "abc", "3", "-5", "1", "",
            "2", "9", "9", "4", "5"]
    result = subprocess.run(
        [sys.executable, os.path.join(FOLDER, "main.py")],
        input="\n".join(keys) + "\n",
        capture_output=True,
        encoding="utf-8",
        env={**os.environ, "PYTHONIOENCODING": "utf-8"},
        timeout=60,
    )
    output = result.stdout
    messages = [
        "5 người chơi: 100245, 532001, 777777, 000003, 888120",
        "Đã ghi lượt của 000999. Tổng 9 lượt.",
        "Người dùng 000999 có 1 lượt.",
        "Mã người dùng không hợp lệ (0-999999).",
        "Lựa chọn không hợp lệ.",
        "n | giải pháp 1 (ms) | giải pháp 2 (ms)",
        "Tạm biệt!",
    ]
    return result.returncode == 0 and all(text in output for text in messages)


CHECKS = [
    ("Thứ tự lượt đầu", check_sample),
    ("Mã ở biên", check_boundary),
    ("Danh sách rỗng", check_empty),
    ("Không đổi danh sách lượt", check_not_changed),
    ("300.000 lượt dưới 1 giây", check_speed),
    ("Nhập sai", check_input),
    ("Chạy main.py", check_main),
]


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    passed = 0
    for number, (name, check) in enumerate(CHECKS, start=1):
        try:
            ok = check()
        except Exception as error:  # một mục lỗi không làm dừng các mục khác
            print(f"   Lỗi: {error}")
            ok = False
        passed += ok
        print(f"{number}. {name}: {'ĐẠT' if ok else 'CHƯA ĐẠT'}")
    print(f"Kết quả: {passed}/{len(CHECKS)} mục")


if __name__ == "__main__":
    main()
