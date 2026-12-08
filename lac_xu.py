import time
MAX_CODE = 999999

def make_turns():
    """Dữ liệu mẫu: 8 lượt lắc theo thứ tự thời gian."""
    return [100245, 532001, 100245, 777777, 3, 100245, 888120, 532001]


def parse_code(text):
    """Đổi chuỗi người dùng nhập thành mã (int). Trả None nếu không hợp lệ."""
    text = text.strip()
    # Chỉ nhận chữ số 0-9: loại chuỗi trống, số âm, có chữ
    if not (text.isascii() and text.isdigit()):
        return None
    # Mã có tối đa 6 chữ số, tức là từ 0 đến 999999
    if len(text) > 6:
        return None
    return int(text)


def format_code(code):
    """In mã đủ 6 chữ số, ví dụ 3 -> '000003'."""
    return f"{code:06d}"


def add_turn(turns, code):
    """Ghi thêm một lượt lắc vào cuối danh sách."""
    turns.append(code)


def count_turns(turns, code):
    """Đếm số lượt lắc của một người."""
    return turns.count(code)


def unique_v1(turns):
    """Giải pháp 1: dò danh sách kết quả trước khi thêm. Thời gian O(n * k)."""
    players = []
    for code in turns:
        if code not in players:  # dò lần lượt từng phần tử
            players.append(code)
    return players


def unique_v2(turns):
    """Giải pháp 2: bảng đánh dấu theo mã người dùng. Thời gian O(n)."""
    # seen[code] = True nghĩa là mã này đã có trong kết quả
    seen = [False] * (MAX_CODE + 1)
    players = []
    for code in turns:
        if not seen[code]:  # tra thẳng theo vị trí, không phải dò
            seen[code] = True
            players.append(code)
    return players


def make_big_turns(n):
    """Tạo n lượt để đo. Mã không trùng nhau khi n <= 1.000.000."""
    return [(i * 7919) % (MAX_CODE + 1) for i in range(n)]


def measure_ms(func, turns):
    """Đo thời gian chạy func(turns), đơn vị mili giây."""
    start = time.perf_counter()
    func(turns)
    return (time.perf_counter() - start) * 1000
