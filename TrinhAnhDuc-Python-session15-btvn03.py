available_seats = 50
flight_revenue = 0.0

MAX_SEATS = 50
BASE_PRICE = 2000.0


def calculate_ticket_price(quantity, ticket_class):
    """
    Tính tổng chi phí vé máy bay.

    Parameters:
        quantity (int): Số lượng vé.
        ticket_class (int): 1 = Economy, 2 = Business.

    Returns:
        tuple[float, float, float]:
        (subtotal, service_fee, final_total)
    """

    if ticket_class == 1:
        unit_price = BASE_PRICE
    else:
        unit_price = BASE_PRICE * 1.5

    subtotal = quantity * unit_price
    service_fee = subtotal * 0.05
    final_total = subtotal + service_fee

    return subtotal, service_fee, final_total


def book_tickets(
        quantity,
        ticket_class,
        subtotal,
        service_fee,
        final_total
):
    global available_seats
    global flight_revenue

    if quantity > available_seats:
        print(
            f"Rất tiếc, chuyến bay chỉ còn "
            f"{available_seats} chỗ trống."
        )
        return False

    available_seats -= quantity
    flight_revenue += final_total

    class_name = "Economy"

    if ticket_class == 2:
        class_name = "Business"

    print("\n-> Xác nhận đặt chỗ:")
    print(
        f"Số lượng: {quantity} | "
        f"Hạng: {class_name}"
    )
    print(f"Tạm tính: ${subtotal}")
    print(f"Phí dịch vụ (5%): ${service_fee}")
    print(f"Tổng thanh toán: ${final_total}")

    print(
        f"Đặt vé thành công! "
        f"Ghế trống còn lại: {available_seats}"
    )

    return True


def cancel_tickets(quantity):
    global available_seats
    global flight_revenue

    if available_seats + quantity > MAX_SEATS:
        print(
            "Lỗi: Số lượng vé hủy vượt quá "
            "số vé đã bán ra."
        )
        return None

    refund_amount = quantity * BASE_PRICE * 0.8

    available_seats += quantity
    flight_revenue -= refund_amount

    if flight_revenue < 0:
        flight_revenue = 0

    return refund_amount


def print_flight_report():
    """
    Hiển thị báo cáo hiện tại của chuyến bay.

    Nội dung báo cáo:
    - Sức chứa tối đa
    - Ghế đã đặt
    - Ghế trống
    - Tổng doanh thu
    """

    booked_seats = MAX_SEATS - available_seats

    print("\n--- TÌNH TRẠNG CHUYẾN BAY VN2026 ---")
    print(f"Sức chứa tối đa: {MAX_SEATS}")
    print(f"Ghế đã đặt: {booked_seats}")
    print(f"Ghế trống: {available_seats}")
    print(
        f"Tổng doanh thu hiện tại: "
        f"${flight_revenue:.2f}"
    )


def main():
    while True:

        print("\n============= SKYBOOKING SYSTEM =============")
        print("Chuyến bay: VN2026 | Khởi hành: Hà Nội")
        print("1. Đặt vé máy bay")
        print("2. Hủy vé & Hoàn tiền")
        print("3. Xem tình trạng chuyến bay")
        print("4. Đóng hệ thống")
        print("=============================================")

        choice = input("Chọn chức năng (1-4): ")

        match choice:

            case "1":

                print("\n--- ĐẶT VÉ MÁY BAY ---")

                try:
                    quantity = int(
                        input("Nhập số lượng vé: ")
                    )

                    if quantity <= 0:
                        print(
                            "Số lượng vé phải lớn hơn 0."
                        )
                        continue

                    ticket_class = int(
                        input(
                            "Chọn hạng vé "
                            "(1: Economy, 2: Business): "
                        )
                    )

                    if ticket_class not in [1, 2]:
                        print(
                            "Hạng vé không hợp lệ."
                        )
                        continue

                    subtotal, service_fee, final_total = (
                        calculate_ticket_price(
                            quantity,
                            ticket_class
                        )
                    )

                    book_tickets(
                        quantity,
                        ticket_class,
                        subtotal,
                        service_fee,
                        final_total
                    )

                except ValueError:
                    print("Dữ liệu nhập không hợp lệ.")

            case "2":

                print("\n--- HỦY VÉ & HOÀN TIỀN ---")

                try:
                    quantity = int(
                        input(
                            "Nhập số lượng vé muốn hủy: "
                        )
                    )

                    if quantity <= 0:
                        print(
                            "Số lượng vé phải lớn hơn 0."
                        )
                        continue

                    refund_amount = cancel_tickets(
                        quantity
                    )

                    if refund_amount is not None:

                        print(
                            f"Hủy vé thành công. "
                            f"Hệ thống đã hoàn lại: "
                            f"${refund_amount} "
                            f"(80% giá cơ bản)."
                        )

                        print(
                            f"Ghế trống hiện tại: "
                            f"{available_seats}"
                        )

                except ValueError:
                    print("Dữ liệu nhập không hợp lệ.")

            case "3":
                print_flight_report()

            case "4":
                print(
                    "Kết thúc phiên làm việc. "
                    "Tạm biệt!"
                )
                break

            case _:
                print(
                    "Lựa chọn không hợp lệ."
                )


if __name__ == "__main__":
    main()