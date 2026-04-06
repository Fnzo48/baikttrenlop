#1
PI = 3.14
r = float(input("Nhập bán kính: "))
chu_vi = 2 * PI * r
print("Chu vi hình tròn:", chu_vi)
#2
a = int(input("Nhập số thứ nhất: "))
b = int(input("Nhập số thứ hai: "))
tong = a + b
hieu = a - b
tich = a * b
print("Tổng:", tong)
print("Hiệu:", hieu)
print("Tích:", tich)
#3
class Book:
    def __init__(self, name, price):  # Constructor
        self.name = name
        self.price = price

    def get_name(self):  # Getter name
        return self.name

    def get_price(self):  # Getter price
        return self.price

    def set_name(self, name):  # Setter name
        self.name = name

    def set_price(self, price):  # Setter price
        self.price = price


# Khởi tạo đối tượng và in price
book = Book("Python OOP", 100000)
print("Giá sách:", book.get_price())  # Output: 100000