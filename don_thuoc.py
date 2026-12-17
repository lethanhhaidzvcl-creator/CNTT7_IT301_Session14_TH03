"""Gom đơn thuốc theo khách cho Nhà thuốc An Khang: tạo đơn, tra đơn của khách, thuốc mua nhiều nhất, hủy đơn."""

import re

_ITEM_PATTERN = re.compile(r"^([A-Za-z0-9]{2,8})\s*x([1-9]|10)$", flags=re.IGNORECASE)


def _normalize_phone(phone_text):
    """Chuẩn hóa số điện thoại (bỏ khoảng trắng) và kiểm tra 10 chữ số bắt đầu bằng 0."""
    cleaned = "".join(str(phone_text).split())
    if len(cleaned) != 10 or not cleaned.startswith("0") or not cleaned.isdigit():
        raise ValueError("Số điện thoại phải gồm 10 chữ số, bắt đầu bằng 0")
    return cleaned


def make_book():
    """Có sẵn. Sổ đơn mẫu: 3 đơn của 2 khách."""
    book = {"orders": {}, "by_phone": {}, "next": 1}
    for phone, items in (("0912345678", "PARA x2, VITC x1"), ("0987654321", "AMOX x1"), ("0912345678", "VITC x3")):
        add_order(book, phone, items)
    return book


def parse_items(text):
    """List (mã thuốc, số lượng) từ chuỗi kiểu "PARA x2, VITC x1"."""
    if not isinstance(text, str) or not text.strip():
        raise ValueError("Dòng thuốc sai dạng: ")

    parsed_items = []
    seen_codes = set()

    # Tách từng dòng thuốc theo dấu phẩy và kiểm tra định dạng + trùng mã
    for raw_part in text.split(","):
        part = raw_part.strip()
        match = _ITEM_PATTERN.fullmatch(part)
        if not match:
            raise ValueError(f"Dòng thuốc sai dạng: {part}")

        code = match.group(1).upper()
        quantity = int(match.group(2))

        if code in seen_codes:
            raise ValueError(f"Thuốc lặp trong đơn: {code}")

        seen_codes.add(code)
        parsed_items.append((code, quantity))

    return parsed_items


def add_order(book, phone_text, items_text):
    """Tạo đơn mới; trả mã đơn DTxxxx."""
    phone = _normalize_phone(phone_text)
    items = parse_items(items_text)

    # Chỉ cấp mã và lưu sổ sau khi số điện thoại và danh sách thuốc đều hợp lệ
    order_id = f"DT{book['next']:04d}"
    book["next"] += 1

    book["orders"][order_id] = {
        "id": order_id,
        "phone": phone,
        "items": items,
    }
    book["by_phone"].setdefault(phone, []).append(order_id)
    return order_id


def orders_of(book, phone_text):
    """List mã đơn của khách theo thứ tự tạo."""
    phone = _normalize_phone(phone_text)
    order_ids = book["by_phone"].get(phone)
    if not order_ids:
        raise ValueError(f"Khách {phone} chưa có đơn")
    return list(order_ids)


def top_medicine(book, phone_text):
    """(mã thuốc, tổng số lượng) khách mua nhiều nhất; bằng nhau thì thuốc xuất hiện trước."""
    order_ids = orders_of(book, phone_text)
    totals = {}

    for order_id in order_ids:
        order = book["orders"].get(order_id)
        if not order:
            continue
        for code, quantity in order["items"]:
            totals[code] = totals.get(code, 0) + quantity

    best_code = None
    best_quantity = -1
    for code, quantity in totals.items():
        if quantity > best_quantity:
            best_code = code
            best_quantity = quantity

    return (best_code, best_quantity)


def cancel_order(book, order_text):
    """Hủy đơn; trả số điện thoại của đơn."""
    order_id = str(order_text).strip().upper()
    order = book["orders"].pop(order_id, None)
    if order is None:
        raise ValueError(f"Không có đơn {order_id}")

    phone = order["phone"]
    phone_orders = book["by_phone"].get(phone)
    if phone_orders is not None:
        if order_id in phone_orders:
            phone_orders.remove(order_id)
        if not phone_orders:
            del book["by_phone"][phone]

    return phone