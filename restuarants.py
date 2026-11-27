# restaurant_bill.py (Modified with 5% Discount)

menu = {
    1: ("Masala Dosa", 80.00),
    2: ("Paneer Butter Masala", 220.00),
    3: ("Veg Biryani", 180.00),
    4: ("Butter Naan", 40.00),
    5: ("Cold Coffee", 90.00),
}

def generate_bill():
    print("========================================")
    print("        WELCOME TO SPICE GARDEN         ")
    print("========================================")
    print("\n----------------- MENU -----------------")
    for item_no, (name, price) in menu.items():
        print(f"{item_no}. {name:<22} ₹{price:.2f}")
    print("----------------------------------------")

    customer_name = input("\nEnter Customer Name: ").strip()

    try:
        choice = int(input("Select Food Item Number (1-5): "))
        if choice not in menu:
            print("Invalid item selection! Please restart and choose 1-5.")
            return

        quantity = int(input("Enter Quantity: "))
        if quantity <= 0:
            print("Quantity must be at least 1.")
            return
    except ValueError:
        print("Invalid input! Please enter numeric values for item and quantity.")
        return

    item_name, item_price = menu[choice]
    subtotal = item_price * quantity
    discount = subtotal * 0.05
    final_bill = subtotal - discount

    print("\n========================================")
    print("              CUSTOMER BILL             ")
    print("========================================")
    print(f"Customer Name   : {customer_name}")
    print(f"Food Item       : {item_name}")
    print(f"Unit Price      : ₹{item_price:.2f}")
    print(f"Quantity        : {quantity}")
    print("----------------------------------------")
    print(f"Subtotal        : ₹{subtotal:.2f}")
    print(f"Discount (5%)   : -₹{discount:.2f}")
    print("----------------------------------------")
    print(f"Final Bill      : ₹{final_bill:.2f}")
    print("========================================")

if __name__ == "__main__":
    generate_bill()