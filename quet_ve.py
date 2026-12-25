"""Quét vé vào phòng chiếu Lotte Cinema: chặn vé quét hai lần, vé lạ, thống kê khách đã vào."""


def make_show():
    """Có sẵn. Vé của suất chiếu mẫu: mã vé -> ghế, theo thứ tự bán."""
    return {"LT1001": "F07", "LT1002": "F08", "LT1003": "G01", "LT1004": "G02",
            "LT1005": "H10", "LT1006": "H11", "LT1007": "A01", "LT1008": "A02"}


def _normalize_code(code_text):
    # Chuẩn hóa mã vé để so sánh cho thống nhất
    return code_text.strip().upper()


def scan(tickets, scanned, code_text):
    """Quét một vé; trả ghế. scanned là set mã vé đã quét."""
    code = _normalize_code(code_text)
    if code in scanned:
        raise ValueError(f"Vé {code} đã quét, ghế {tickets[code]}")
    if code not in tickets:
        raise ValueError(f"Vé không thuộc suất chiếu này: {code}")
    scanned.add(code)
    return tickets[code]


def refund(tickets, scanned, code_text):
    """Hoàn vé chưa quét; trả ghế được trả lại."""
    code = _normalize_code(code_text)
    if code in scanned:
        raise ValueError("Vé đã quét, không hoàn được")
    if code not in tickets:
        raise ValueError(f"Vé không thuộc suất chiếu này: {code}")
    return tickets.pop(code)


def arrived_line(tickets, scanned):
    """Dòng "Đã vào k/n khách"."""
    return f"Đã vào {len(scanned)}/{len(tickets)} khách"


def not_arrived(tickets, scanned):
    """List "mã (ghế)" của vé chưa quét, theo thứ tự bán."""
    result = []
    for code, seat in tickets.items():
        if code not in scanned:
            result.append(f"{code} ({seat})")
    return result
