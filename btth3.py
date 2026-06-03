# luồng dữ liệu: nhập case menu thực hiện chức năng --> nhập số lượng vé muốn mua và loại vé (case 1) --> tính toán chi phí và xuất ra thông báo kết quả
# --> nhập số lượng vé muốn hủy(case 2) --> đưa thông báo hủy vé và số tiền hoàn lại
# --> in ra kết quả tình trạng chuyến bay (case 3)

# lí do biến tổng doanh thu phải là biến toàn cục: để giúp cho tổng doanh thu tồn tại xuyên suốt chương trình
available_seats = 50
flight_revenue = 0.0
BASE_PRICE = 2000.0
MAX_SEATS = 50

def calculate_cost(quantity, ticket_class):
    match ticket_class:
        case 1:
            price = BASE_PRICE
        case 2:
            price = BASE_PRICE * 1.5
        case _:
            return 0.0
            
    subtotal = price * quantity
    service_fee = subtotal * 0.05
    return subtotal + service_fee

def process_booking():
    global available_seats, flight_revenue
    
    print("--- ĐẶT VÉ MÁY BAY ---")
    q_input = input("Nhập số lượng vé: ")
    c_input = input("Chọn hạng vé (1: Economy, 2: Business): ")
    
    if not (q_input.isdigit() and c_input in ['1', '2']):
        print("Lỗi: Dữ liệu nhập không hợp lệ hoặc sai định dạng.")
        return
        
    quantity = int(q_input)
    ticket_class = int(c_input)
    
    if quantity <= 0:
        print("Lỗi: Số lượng vé phải lớn hơn 0.")
        return

    if quantity > available_seats:
        print(f"Rất tiếc, chuyến bay chỉ còn {available_seats} chỗ trống.")
        return

    total_cost = calculate_cost(quantity, ticket_class)
    available_seats -= quantity
    flight_revenue += total_cost
    
    class_name = "Economy" if ticket_class == 1 else "Business"
    single_price = BASE_PRICE if ticket_class == 1 else BASE_PRICE * 1.5
    subtotal = single_price * quantity
    service_fee = subtotal * 0.05
    
    print("-> Xác nhận đặt chỗ:")
    print(f"Số lượng: {quantity} | Hạng: {class_name}")
    print(f"Tạm tính: ${subtotal:.1f}")
    print(f"Phí dịch vụ (5%): ${service_fee:.1f}")
    print(f"Tổng thanh toán: ${total_cost:.1f}")
    print(f"Đặt vé thành công! Ghế trống còn lại: {available_seats}")


def process_refund():
    global available_seats, flight_revenue
    
    print("--- HỦY VÉ & HOÀN TIỀN ---")
    q_refund = input("Nhập số lượng vé muốn hủy: ")
    
    if not q_refund.isdigit():
        print("Lỗi: Vui lòng nhập một số nguyên dương.")
        return
        
    quantity = int(q_refund)
    if quantity <= 0:
        print("Lỗi: Số lượng hủy phải lớn hơn 0.")
        return

    if available_seats + quantity > MAX_SEATS:
        print("Lỗi: Số lượng vé hủy vượt quá số vé đã bán ra.")
        return

    refund_amount = (BASE_PRICE * 0.8) * quantity
    available_seats += quantity
    flight_revenue -= refund_amount
    
    print(f"Hủy vé thành công. Hệ thống đã hoàn lại: ${refund_amount:.1f} (80% giá cơ bản).")
    print(f"Ghế trống hiện tại: {available_seats}")


def show_flight_status():
    booked_seats = MAX_SEATS - available_seats
    print(f"--- TÌNH TRẠNG CHUYẾN BAY VN2026 ---")
    print(f"Sức chứa tối đa: {MAX_SEATS}")
    print(f"Ghế đã đặt: {booked_seats}")
    print(f"Ghế trống: {available_seats}")
    print(f"Tổng doanh thu hiện tại: ${flight_revenue:.1f}")



running = True
while running:
    print("================ SKYBOOKING SYSTEM ================")
    print("Chuyến bay: VN2026 | Khởi hành: Hà Nội")
    print("1. Đặt vé máy bay")
    print("2. Hủy vé & Hoàn tiền")
    print("3. Xem tình trạng chuyến bay")
    print("4. Đóng hệ thống")
    print("===================================================")
    
    choice = input("Chọn chức năng (1-4): ").strip()
    
    match choice:
        case '1':
            process_booking()
        case '2':
            process_refund()
        case '3':
            show_flight_status()
        case '4':
            print("Chương trình kết thúc")
            running = False
        case _:
            print("Lựa chọn không hợp lệ. Vui lòng nhập lại")
