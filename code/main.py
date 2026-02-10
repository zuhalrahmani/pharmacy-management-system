# =========================
# Pharmacy Management System
# =========================

class Medicine:
    def __init__(self, name, price, quantity, expiry):
        self.name = name
        self.price = price
        self.quantity = quantity
        self.expiry = expiry


class Pharmacy:
    def __init__(self):
        self.medicines = []
        self.users = {"warsak pharmacy": "1234", "cashier": "1111"}
        self.logged_in = False

    # -----------------------
    # Login System
    # -----------------------
    def login(self):
        print("\n--- Login ---")
        username = input("Username: ")
        password = input("Password: ")

        if username in self.users and self.users[username] == password:
            self.logged_in = True
            print("Login Successful ")
        else:
            print("Invalid Login ")

    # -----------------------
    # Add Medicine
    # -----------------------
    def add_medicine(self):
        print("\n--- Add Medicine ---")
        name = input("Medicine Name: ")
        price = float(input("Price: "))
        quantity = int(input("Quantity: "))
        expiry = input("Expiry Date: ")

        med = Medicine(name, price, quantity, expiry)  #object creation
        self.medicines.append(med) #object calling
        print("Medicine Added Successfully ")

    # -----------------------
    # View Medicines
    # -----------------------
    def view_medicines(self):
        print("\n--- Medicine List ---")
        if len(self.medicines) == 0:
            print("No medicines available.")
            return

        for i, med in enumerate(self.medicines):
            print(i+1, med.name, "| Price:", med.price,
                  "| Qty:", med.quantity,
                  "| Expiry:", med.expiry)

    # -----------------------
    # Update Medicine
    # -----------------------
    def update_medicine(self):
        self.view_medicines()
        index = int(input("Enter medicine number to update: ")) - 1

        if index >= 0 and index < len(self.medicines):
            med = self.medicines[index]
            med.price = float(input("New Price: "))
            med.quantity = int(input("New Quantity: "))
            print("Medicine Updated ")
        else:
            print("Invalid selection ")

    # -----------------------
    # Delete Medicine
    # -----------------------
    def delete_medicine(self):
        self.view_medicines()
        index = int(input("Enter medicine number to delete: ")) - 1

        if index >= 0 and index < len(self.medicines):
            del self.medicines[index]
            print("Medicine Deleted ")
        else:
            print("Invalid selection ")

    # -----------------------
    # Low Stock Check
    # -----------------------
    def check_low_stock(self):
        print("\n--- Low Stock Medicines ---")
        for med in self.medicines:
            if med.quantity <= 5:
                print(med.name, "is LOW in stock ")

    # -----------------------
    # Sell Medicine
    # -----------------------
    def sell_medicine(self):
        self.view_medicines()
        index = int(input("Select medicine number: ")) - 1
        qty = int(input("Enter quantity: "))

        if index >= 0 and index < len(self.medicines):
            med = self.medicines[index]

            if qty <= med.quantity:
                total = qty * med.price
                
                med.quantity -= qty 
                print("Total Bill: Rs", total)
                print("Sale Successful ")
            else:
                print("Not enough stock ")
        else:
            print("Invalid selection ")

    # -----------------------
    # Reports
    # -----------------------
    def generate_report(self):
        print("\n--- Stock Report ---")
        for med in self.medicines:
            print(med.name, "| Quantity:", med.quantity)

    # -----------------------
    # Main Menu
    # -----------------------
    def menu(self):
        while True:
            print("\n===== Pharmacy Menu =====")
            print("1. Add Medicine")
            print("2. View Medicines")
            print("3. Update Medicine")
            print("4. Delete Medicine")
            print("5. Sell Medicine")
            print("6. Low Stock Alert")
            print("7. Stock Report")
            print("8. Exit")

            choice = input("Enter choice: ")

            if choice == "1":
                self.add_medicine()
            elif choice == "2":
                self.view_medicines()
            elif choice == "3":
                self.update_medicine()
            elif choice == "4":
                self.delete_medicine()
            elif choice == "5":
                self.sell_medicine()
            elif choice == "6":
                self.check_low_stock()
            elif choice == "7":
                self.generate_report()
            elif choice == "8":
                print("Goodbye ")
                break
            else:
                print("Invalid choice ")


# =========================
# Program Start
# =========================

pharmacy = Pharmacy()
pharmacy.login()

if pharmacy.logged_in:
    pharmacy.menu()

