"""Chương trình menu dòng lệnh bảng doanh số TGDĐ. Chạy: python main.py"""
from doanh_so import (make_staff, format_staff, add_sales, remove_staff, ranking, best_and_worst,
                      count_kpi, average_sales)

EMPTY = "Chưa có nhân viên nào."


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== TGDĐ QUẬN 7 - DOANH SỐ THÁNG =====")
    print("1. Xem bảng doanh số")
    print("2. Cập nhật nhân viên")
    print("3. Cao nhất và thấp nhất")
    print("4. Thống kê")
    print("5. Thoát")


def print_rows(rows):
    """In mỗi nhân viên một dòng có số thứ tự."""
    for index, member in enumerate(rows, start=1):
        print(f"{index}. {format_staff(member)}")


def view_menu(staff):
    """Chức năng 1, menu phụ: 1 theo thứ tự trong bảng, 2 xếp hạng doanh số giảm dần."""
    if not staff:
        print(EMPTY)
        return

    print("1. Theo thứ tự trong bảng  2. Xếp hạng doanh số")
    choice = input("Chọn cách xem: ").strip()

    if choice == "1":
        print_rows(staff)
    elif choice == "2":
        # Gọi ranking() để xếp hạng trên danh sách mới, không đổi bảng gốc
        print_rows(ranking(staff))
    else:
        print("Lựa chọn không hợp lệ.")


def update_menu(staff):
    """Chức năng 2, menu phụ: 1 cộng doanh số đơn mới, 2 xóa nhân viên nghỉ việc."""
    print("1. Cộng doanh số đơn mới  2. Xóa nhân viên nghỉ việc")
    choice = input("Chọn thao tác: ").strip()

    if choice == "1":
        code = input("Mã nhân viên: ")
        amount_text = input("Doanh số đơn mới (triệu): ")
        try:
            updated_member = add_sales(staff, code, amount_text)
            print(f"Đã cập nhật: {format_staff(updated_member)}")
        except ValueError as err:
            print(f"Lỗi: {err}")
    elif choice == "2":
        code = input("Mã nhân viên cần xóa: ")
        try:
            removed_member = remove_staff(staff, code)
            print(f"Đã xóa: {format_staff(removed_member)}")
        except ValueError as err:
            print(f"Lỗi: {err}")
    else:
        print("Lựa chọn không hợp lệ.")


def stats_menu(staff):
    """Chức năng 4, menu phụ: 1 đếm nhân viên đạt KPI (hỏi ngưỡng), 2 doanh số trung bình."""
    if not staff:
        print(EMPTY)
        return

    print("1. Số nhân viên đạt KPI  2. Doanh số trung bình")
    choice = input("Chọn thống kê: ").strip()

    if choice == "1":
        threshold_text = input("Ngưỡng KPI (triệu): ")
        try:
            passed_count = count_kpi(staff, threshold_text)
            threshold_value = int(threshold_text.strip())
            print(f"Đạt KPI {threshold_value} triệu: {passed_count}/{len(staff)} nhân viên.")
        except ValueError as err:
            print(f"Lỗi: {err}")
    elif choice == "2":
        avg_sales = average_sales(staff)
        # Định dạng 1 chữ số thập phân và đổi dấu chấm sang dấu phẩy
        avg_text = f"{avg_sales:.1f}".replace(".", ",")
        print(f"Doanh số trung bình: {avg_text} triệu")
    else:
        print("Lựa chọn không hợp lệ.")