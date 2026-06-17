# Hệ thống Thẻ Thành Viên Rikkei Coffee

class MemberCard:
    def __init__(self, customer_name, points=0):
        self.customer_name = customer_name
        self.__points = 0

        # Dùng setter để kiểm tra dữ liệu ngay khi khởi tạo
        self.points = points

    @property
    def points(self):
        """Cho phép đọc điểm"""
        return self.__points

    @points.setter
    def points(self, value):
        """Kiểm tra dữ liệu trước khi cập nhật điểm"""
        if isinstance(value, int) and value >= 0:
            self.__points = value
        else:
            print("Dữ liệu điểm không hợp lệ!")

    def add_points(self, amount):
        """Cộng thêm điểm"""
        if isinstance(amount, int) and amount > 0:
            self.__points += amount
        else:
            print("Số điểm cộng thêm không hợp lệ!")

    @staticmethod
    def is_eligible_for_voucher(bill_amount):
        """Kiểm tra hóa đơn có đủ điều kiện nhận voucher không"""
        return bill_amount >= 200000


# ==========================
# KỊCH BẢN TEST
# ==========================

card1 = MemberCard("Le Van C", 100)

print("===== THÔNG TIN BAN ĐẦU =====")
print(f"Khách hàng: {card1.customer_name}")
print(f"Điểm hiện tại: {card1.points}")

# ==========================
# THỬ NHẬP SAI DỮ LIỆU
# ==========================

print("\n===== THỬ GÁN ĐIỂM ÂM =====")

card1.points = -50

print(f"Điểm hiện tại: {card1.points}")

# ==========================
# THỬ GÁN CHUỖI
# ==========================

print("\n===== THỬ GÁN CHUỖI =====")

card1.points = "một trăm"

print(f"Điểm hiện tại: {card1.points}")

# ==========================
# CỘNG ĐIỂM HỢP LỆ
# ==========================

print("\n===== CỘNG ĐIỂM =====")

card1.add_points(50)

print(f"Điểm hiện tại: {card1.points}")

# ==========================
# STATIC METHOD
# ==========================

print("\n===== KIỂM TRA VOUCHER =====")

result = MemberCard.is_eligible_for_voucher(250000)

print(
    f"Hóa đơn 250000 VNĐ có được tặng Voucher không? {result}"
)