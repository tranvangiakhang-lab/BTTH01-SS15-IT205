inventory_stock = 100
total_revenue = 0.0

menu = """
========== TECHSTORE MANAGEMENT SYSTEM ==========
1. Nhập thêm hàng vào kho
2. Bán hàng (Tính toán hóa đơn)
3. Xem báo cáo tổng quan
4. Thoát chương trình
=================================================
"""
def add_stock(amount):
    global inventory_stock
    inventory_stock += amount
    print(f"Đã nhập thành công {amount} sản phẩm.")
    print(f"Tồn kho hiện tại: {inventory_stock}")

def process_sale(quantity):
    global inventory_stock, total_revenue
    if quantity < 0:
        print("Số luọng không đc bé hơn 0")
        return False
    if quantity > inventory_stock :
        print(f"Lỗi không đủ hàng trong kho. Số lượng kho còn lại là {inventory_stock}")
        return False
    return True


def calculate_final_price(quantity, price):
        global inventory_stock, total_revenue
        discount = 0
        total_temp = quantity * price

        if total_temp >= 1000:
                discount = total_temp * 0.1

        vat = (total_temp - discount) * 0.08

        final_total = total_temp - discount + vat

        inventory_stock -= quantity

        total_revenue += final_total

        bill = f"""
-> Hoa don chi tiet:
So luong: {quantity} | don gia: ${price}
Giam gia (10%): ${discount}
Thue VAT (8%): ${vat}
Tong thanh toan: ${final_total}
Da ban thanh cong!
"""
        print(bill)

def print_report():
        print(f"ton kho hien tai: {inventory_stock}")
        print(f"Tong doanh thu hien tai: ")

while True:
        print(menu)
        select = int(input("Chọn chức năng (1-4): "))
        if select == 1:
                    print("--- NHẬP HÀNG ---")
                    amount = int(input("Nhập số lượng sản phẩm muốn thêm: "))
                    add_stock(amount)
        elif select == 2:
                print("--- BÁN HÀNG ---")
                quantity = int(input("nhap so luong mua: "))
                price = int(input("nhap don gia ($): "))
                if process_sale(quantity):
                        calculate_final_price(quantity, price)
        elif select == 3:
                print("--- BÁO CÁO KINH DOANH ---")
                print_report()
        elif select == 4:
                print("Thoát chương trình thành công!")
                break
        else:
                print("Vui lòng chọn đúng chức năng từ 1 - 4!")