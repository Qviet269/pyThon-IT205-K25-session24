# Hệ thống quản lý hóa đơn Rikkei Coffee

class CoffeeOrder:
    # Class Attribute: Thuế VAT dùng chung cho toàn hệ thống
    vat_rate = 0.10

    def __init__(self, table_number):
        self.table_number = table_number
        # Encapsulation: Ẩn thuộc tính tổng tiền
        self.__total_amount = 0

    def add_item(self, price):
        """Thêm món vào hóa đơn"""
        if price > 0:
            self.__total_amount += price

    @property
    def total_amount(self):
        """Chỉ cho phép đọc tổng tiền, không cho sửa trực tiếp"""
        return self.__total_amount

    def calculate_final_bill(self):
        """Tính tổng hóa đơn sau VAT"""
        return self.__total_amount * (1 + CoffeeOrder.vat_rate)

    @classmethod
    def update_vat_rate(cls, new_rate):
        """Cập nhật VAT cho toàn bộ hệ thống"""
        if 0 <= new_rate <= 1:
            cls.vat_rate = new_rate
            print(f"Đã cập nhật VAT toàn hệ thống thành {new_rate * 100:.0f}%")
        else:
            print("Thuế VAT không hợp lệ!")


# ==========================
# KỊCH BẢN KIỂM THỬ HỆ THỐNG
# ==========================

# Tạo hóa đơn cho 2 bàn
order_table1 = CoffeeOrder("Bàn 1")
order_table2 = CoffeeOrder("Bàn 2")

# Khách gọi món
order_table1.add_item(50000)  # Cà phê sữa
order_table2.add_item(30000)  # Trà đào

print("===== TRƯỚC KHI CẬP NHẬT VAT =====")
print(f"{order_table1.table_number}: {order_table1.total_amount} VNĐ")
print(f"{order_table2.table_number}: {order_table2.total_amount} VNĐ")

print(f"VAT Bàn 1: {order_table1.vat_rate}")
print(f"VAT Bàn 2: {order_table2.vat_rate}")

print(
    f"Tổng thanh toán Bàn 1: "
    f"{order_table1.calculate_final_bill():,.0f} VNĐ"
)
print(
    f"Tổng thanh toán Bàn 2: "
    f"{order_table2.calculate_final_bill():,.0f} VNĐ"
)

# ==========================
# THỬ GIAN LẬN
# ==========================

print("\n===== THỬ GIAN LẬN =====")

try:
    order_table1.total_amount = 0
except AttributeError as error:
    print("Không thể sửa tổng tiền trực tiếp!")
    print("Lỗi:", error)

print(
    f"Tổng tiền Bàn 1 sau khi thử gian lận: "
    f"{order_table1.total_amount} VNĐ"
)

# ==========================
# QUẢN LÝ CẬP NHẬT VAT
# ==========================

print("\n===== CẬP NHẬT VAT =====")

CoffeeOrder.update_vat_rate(0.08)

print(f"VAT Bàn 1: {order_table1.vat_rate}")
print(f"VAT Bàn 2: {order_table2.vat_rate}")

# ==========================
# KIỂM TRA SAU CẬP NHẬT
# ==========================

print("\n===== SAU KHI CẬP NHẬT VAT =====")

print(
    f"Tổng thanh toán Bàn 1: "
    f"{order_table1.calculate_final_bill():,.0f} VNĐ"
)

print(
    f"Tổng thanh toán Bàn 2: "
    f"{order_table2.calculate_final_bill():,.0f} VNĐ"
)