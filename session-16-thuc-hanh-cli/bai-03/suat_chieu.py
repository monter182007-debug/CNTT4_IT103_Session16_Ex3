"""Lịch suất chiếu Galaxy Cinema: xếp theo giờ hoặc theo ghế trống, thêm suất, đặt vé."""


def make_shows():
    """Có sẵn. Dữ liệu mẫu: list các suất [mã suất, tên phim, giờ HH:MM, số ghế trống]."""
    return [["S1", "Mắt Biếc 2", "19:30", 42], ["S2", "Lật Mặt 8", "09:15", 120], ["S3", "Mắt Biếc 2", "14:00", 5],
            ["S4", "Hoạt hình Tí Hon", "10:45", 0], ["S5", "Lật Mặt 8", "21:50", 42]]


def check_time(text):
    """Giờ dạng HH:MM từ 08:00 đến 23:59; trả chuỗi đã bỏ khoảng trắng."""
    time_text = text.strip()
    if len(time_text) != 5:
        raise ValueError("Giờ chiếu phải có dạng HH:MM từ 08:00 đến 23:59")
    if time_text[2] != ":":
        raise ValueError("Giờ chiếu phải có dạng HH:MM từ 08:00 đến 23:59")
    hour_text = time_text[0:2]
    minute_text = time_text[3:5]
    if not hour_text.isdigit() or not minute_text.isdigit():
        raise ValueError("Giờ chiếu phải có dạng HH:MM từ 08:00 đến 23:59")
    hour = int(hour_text)
    minute = int(minute_text)
    if hour < 8 or hour > 23 or minute < 0 or minute > 59:
        raise ValueError("Giờ chiếu phải có dạng HH:MM từ 08:00 đến 23:59")
    return time_text


def find_show(shows, code):
    """Suất có mã code (không phân biệt hoa thường); không có thì ValueError."""
    code_text = str(code).strip().upper()
    for show in shows:
        if show[0].upper() == code_text:
            return show
    raise ValueError("Không có suất " + code_text)


def add_show(shows, code, film, time_text, seats_text):
    """Thêm suất; trả mã suất."""
    code_text = str(code).strip().upper()
    if code_text == "":
        raise ValueError("Mã suất trống hoặc đã có: " + code_text)
    for show in shows:
        if show[0].upper() == code_text:
            raise ValueError("Mã suất trống hoặc đã có: " + code_text)
    time_checked = check_time(time_text)
    try:
        seats = int(seats_text)
    except (TypeError, ValueError):
        raise ValueError("Số ghế phải là số nguyên từ 0 đến 200")
    if seats < 0 or seats > 200:
        raise ValueError("Số ghế phải là số nguyên từ 0 đến 200")
    film_text = str(film).strip()
    shows.append([code_text, film_text, time_checked, seats])
    return code_text


def sort_shows(shows, mode):
    """(list MỚI đã xếp, số lượt) bằng Bubble sort có cờ; mode "gio": giờ tăng dần, "ghe": ghế trống giảm dần; cùng khóa theo mã."""
    copied_shows = []
    for show in shows:
        copied_shows.append([show[0], show[1], show[2], show[3]])
    if mode != "gio" and mode != "ghe":
        raise ValueError("Chế độ xếp không hợp lệ")
    pass_count = 0
    if len(copied_shows) == 0:
        return copied_shows, 0
    while True:
        swapped = False
        pass_count = pass_count + 1
        i = 0
        while i < len(copied_shows) - 1:
            first = copied_shows[i]
            second = copied_shows[i + 1]
            should_swap = False
            if mode == "gio":
                if second[2] < first[2]:
                    should_swap = True
                elif second[2] == first[2] and second[0].upper() < first[0].upper():
                    should_swap = True
            else:
                if second[3] > first[3]:
                    should_swap = True
                elif second[3] == first[3] and second[0].upper() < first[0].upper():
                    should_swap = True
            if should_swap:
                copied_shows[i], copied_shows[i + 1] = copied_shows[i + 1], copied_shows[i]
                swapped = True
            i = i + 1
        if not swapped:
            return copied_shows, pass_count


def book(shows, code, qty_text):
    """Đặt qty vé (1 đến 10) cho suất code; trả số ghế còn lại."""
    try:
        qty = int(qty_text)
    except (TypeError, ValueError):
        raise ValueError("Số vé phải từ 1 đến 10")
    if qty < 1 or qty > 10:
        raise ValueError("Số vé phải từ 1 đến 10")
    show = find_show(shows, code)
    code_text = show[0].upper()
    if qty > show[3]:
        if show[3] == 0:
            raise ValueError("Suất " + code_text + " chỉ còn 0 ghế")
        raise ValueError("Suất " + code_text + " chỉ còn " + str(show[3]) + " ghế")
    show[3] = show[3] - qty
    return show[3]
