"""Ghép hai phòng vừa đúng ngân sách cho đoàn trên iVIVU: xếp theo giá rồi dùng hai con trỏ."""


def by_price(room):
    """Có sẵn. Khóa sắp xếp: (giá, mã phòng)."""
    return room[1], room[0]


def sort_rooms(rooms):
    """Trả list mới gồm các phòng xếp tăng dần theo giá, cùng giá thì theo mã phòng; không đổi list rooms."""
    return sorted(rooms, key=by_price)


def find_pair(sorted_rooms, budget):
    """Hai con trỏ trên list đã xếp theo giá: trả ((lo, hi), số bước) với lo < hi và tổng hai giá bằng budget, hoặc (None, số bước)."""
    lo = 0
    hi = len(sorted_rooms) - 1
    steps = 0
    while lo < hi:
        steps += 1
        total = sorted_rooms[lo][1] + sorted_rooms[hi][1]
        if total == budget:
            return (lo, hi), steps
        if total > budget:
            # Phòng đắt nhất ghép với phòng rẻ nhất vẫn vượt, nên bỏ phòng đắt nhất
            hi -= 1
        else:
            # Phòng rẻ nhất ghép với phòng đắt nhất vẫn thiếu, nên bỏ phòng rẻ nhất
            lo += 1
    return None, steps


def format_line(sorted_rooms, budget):
    """Tạo dòng kết quả từ list đã xếp."""
    pair, steps = find_pair(sorted_rooms, budget)
    if pair is None:
        return f"Ngân sách {budget}: không ghép được, {steps} bước"
    lo, hi = pair
    code1, price1 = sorted_rooms[lo]
    code2, price2 = sorted_rooms[hi]
    return f"Ngân sách {budget}: {code1} ({price1}) + {code2} ({price2}), {steps} bước"


def pair_rooms(rooms, budget):
    """Dòng kết quả cho một ngân sách: "Ngân sách 1310: P204 (610) + P101 (700), 6 bước" hoặc "Ngân sách 1040: không ghép được, 6 bước"."""
    return format_line(sort_rooms(rooms), budget)


def pair_many(rooms, budgets):
    """List dòng kết quả cho nhiều ngân sách; chỉ xếp danh sách phòng một lần."""
    sorted_rooms = sort_rooms(rooms)
    lines = []
    for budget in budgets:
        lines.append(format_line(sorted_rooms, budget))
    return lines


if __name__ == "__main__":
    rooms = [("P101", 700), ("P102", 450), ("P203", 950), ("P204", 610), ("P305", 520), ("P306", 890), ("P407", 780)]
    for line in pair_many(rooms, [1310, 1400, 1040, 2000]):
        print(line)
    print(pair_rooms([("P501", 700), ("P502", 700)], 1400))
    print(pair_rooms([("P501", 700)], 1400))
    print(rooms[0])
