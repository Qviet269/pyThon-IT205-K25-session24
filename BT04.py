import re

class MenuItem:
    # Class Attribute
    service_charge = 0.0

    def __init__(self, item_id, item_name, base_price):
        self.item_id = item_id
        self.item_name = item_name
        self.__base_price = base_price
        self.__is_available = True

    # Getter cho base_price
    @property
    def base_price(self):
        return self.__base_price

    # Setter cho base_price có validate
    @base_price.setter
    def base_price(self, new_price):
        if new_price <= 0:
            print("Giá đồ uống phải lớn hơn 0!")
            print("Giá cũ được giữ nguyên.")
        else:
            self.__base_price = new_price
            print("Cập nhật giá gốc thành công!")

    # Getter cho is_available
    @property
    def is_available(self):
        return self.__is_available

    # Instance Method: Tính giá niêm yết công khai
    def calculate_selling_price(self):
        return self.__base_price + (self.__base_price * MenuItem.service_charge)

    # Instance Method: Đảo trạng thái bán hàng
    def toggle_availability(self):
        self.__is_available = not self.__is_available

    # Class Method: Cập nhật phụ phí toàn hệ thống
    @classmethod
    def update_service_charge(cls, new_rate):
        cls.service_charge = new_rate

    # Static Method: Kiểm tra tính hợp lệ của mã món
    @staticmethod
    def is_valid_item_id(item_code):
        if len(item_code) != 4:
            return False
        return bool(re.match(r"^[A-Z]{2}\d{2}$", item_code))




def show_menu(menu_db):
    print("\n--- THỰC ĐƠN RIKKEI COFFEE ---")
    for idx, item in enumerate(menu_db, 1):
        status_str = "Đang bán" if item.is_available else "Hết hàng"
        selling_price = item.calculate_selling_price()
        print(f"{idx}. Mã: {item.item_id} | Tên: {item.item_name:<15} | Trạng thái: {status_str:<9} | Giá niêm yết: {selling_price:,.0f} VNĐ")


def add_new_item(menu_db):
    print("\n--- THÊM MÓN MỚI VÀO MENU ---")
    item_id = input("Nhập mã món: ").strip()
    
    if not MenuItem.is_valid_item_id(item_id):
        print("\nMã món không hợp lệ!")
        print("Mã món phải gồm 2 chữ cái in hoa và 2 chữ số. Ví dụ: CF01.")
        return
        
    # Kiểm tra trùng lặp mã món
    for item in menu_db:
        if item.item_id == item_id:
            print("\nLỗi: Mã món này đã tồn tại trong thực đơn hệ thống!")
            return
        
    item_name = input("Nhập tên món: ").strip()
    try:
        base_price = float(input("Nhập giá gốc: ").strip())
    except ValueError:
        print("Giá nhập vào phải là một con số số học hợp lệ!")
        return
        
    new_item = MenuItem(item_id, item_name, base_price)
    menu_db.append(new_item)
    print("\nThêm món mới thành công!")


def update_item_status(menu_db):
    print("\n--- CẬP NHẬT TRẠNG THÁI MÓN ---")
    search_id = input("Nhập mã món cần cập nhật: ").strip()
    
    for item in menu_db:
        if item.item_id == search_id:
            item.toggle_availability()
            status_str = "ĐANG BÁN!" if item.is_available else "HẾT HÀNG!"
            print(f">> Đã cập nhật {item.item_name} thành {status_str}")
            return
            
    print("Không tìm thấy mã món yêu cầu trong thực đơn.")


def adjust_base_price(menu_db):
    print("\n--- ĐIỀU CHỈNH GIÁ GỐC CỦA MÓN ---")
    search_id = input("Nhập mã món cần đổi giá: ").strip()
    
    for item in menu_db:
        if item.item_id == search_id:
            try:
                new_price = float(input("Nhập giá tiền mới: ").strip())
            except ValueError:
                print("Giá trị tiền nhập vào không hợp lệ!")
                return
            item.base_price = new_price
            return
            
    print("Không tìm thấy mã món yêu cầu trong thực đơn.")


def change_system_service_charge():
    print("\n--- CẬP NHẬT PHỤ PHÍ DỊCH VỤ TOÀN HỆ THỐNG ---")
    current_percent = int(MenuItem.service_charge * 100)
    print(f"Phụ phí hiện tại: {current_percent}%")
    try:
        new_rate = float(input("Nhập phụ phí mới. Ví dụ 0.1 tương ứng 10%: ").strip())
    except ValueError:
        print("Tỷ lệ phụ phí không đúng định dạng chữ số!")
        return
        
    MenuItem.update_service_charge(new_rate)
    print("Cập nhật phụ phí dịch vụ thành công!")




# Khởi lập danh sách đối tượng đồ uống gốc (Mock data)
menu_db = [
    MenuItem("CF01", "Cà Phê Đen", 30000),
    MenuItem("CF02", "Bạc Xỉu", 45000),
    MenuItem("TE01", "Trà Đào Cam Sả", 50000)
]

while True:
    print("\n===== HỆ THỐNG QUẢN LÝ THỰC ĐƠN RIKKEI COFFEE =====")
    print("1. Xem thực đơn & Giá niêm yết")
    print("2. Thêm món mới vào menu")
    print("3. Cập nhật trạng thái (Hết hàng/Còn hàng)")
    print("4. Điều chỉnh giá gốc của món")
    print("5. Cập nhật phụ phí dịch vụ toàn hệ thống")
    print("6. Thoát chương trình")
    print("======================================================")
    
    choice = input("Chọn chức năng (1-6): ").strip()
    
    match choice:
        case "1":
            show_menu(menu_db)
        case "2":
            add_new_item(menu_db)
        case "3":
            update_item_status(menu_db)
        case "4":
            adjust_base_price(menu_db)
        case "5":
            change_system_service_charge()
        case "6":
            print("Cảm ơn bạn đã sử dụng hệ thống Rikkei Coffee!")
            break
        case _:
            print("Lựa chọn chức năng không hợp lệ. Vui lòng nhập từ 1 đến 6.")