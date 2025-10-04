import sqlite3

# ---------------- Database Setup ----------------
conn = sqlite3.connect("shop.db")
cursor = conn.cursor()

# Admin table
cursor.execute("""
CREATE TABLE IF NOT EXISTS admin (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT UNIQUE,
    password TEXT
)
""")

# Customer table
cursor.execute("""
CREATE TABLE IF NOT EXISTS customer (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT UNIQUE,
    password TEXT
)
""")

# Product table
cursor.execute("""
CREATE TABLE IF NOT EXISTS product (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    price INTEGER,
    quantity INTEGER
)
""")

# Cart table
cursor.execute("""
CREATE TABLE IF NOT EXISTS cart (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    customer_id INTEGER,
    product_name TEXT,
    price INTEGER,
    quantity INTEGER,
    total INTEGER
)
""")

conn.commit()

# ---------------- ADMIN FUNCTIONS ----------------
def register_admin():
    username = input("Enter username: ")
    password = input("Enter password: ")
    try:
        cursor.execute("INSERT INTO admin (username,password) VALUES (?,?)", (username,password))
        conn.commit()
        print("Admin registered successfully!")
    except:
        print("Username already exists!")

def login_admin():
    username = input("Enter username: ")
    password = input("Enter password: ")
    cursor.execute("SELECT * FROM admin WHERE username=? AND password=?", (username,password))
    user = cursor.fetchone()
    if user:
        print("Login successful!")
        admin_menu()
    else:
        print("Invalid credentials!")

def admin_menu():
    while True:
        print("\n--- Admin Menu ---")
        print("1. Add Product\n2. Remove Product\n3. Update Product\n4. Display Products\n5. Exit")
        choice = int(input("Enter choice: "))

        if choice == 1:
            name = input("Enter product name: ")
            price = int(input("Enter price: "))
            quantity = int(input("Enter quantity: "))
            cursor.execute("INSERT INTO product (name,price,quantity) VALUES (?,?,?)", (name,price,quantity))
            conn.commit()
            print("Product added successfully!")

        elif choice == 2:
            name = input("Enter product name to remove: ")
            cursor.execute("DELETE FROM product WHERE name=?", (name,))
            conn.commit()
            print("Product removed!")

        elif choice == 3:
            old_name = input("Enter product name to update: ")
            cursor.execute("SELECT * FROM product WHERE name=?", (old_name,))
            if cursor.fetchone():
                new_name = input("Enter new product name: ")
                price = int(input("Enter price: "))
                quantity = int(input("Enter quantity: "))
                cursor.execute("UPDATE product SET name=?, price=?, quantity=? WHERE name=?",
                               (new_name,price,quantity,old_name))
                conn.commit()
                print("Product updated!")
            else:
                print("Product not found!")

        elif choice == 4:
            cursor.execute("SELECT * FROM product")
            for row in cursor.fetchall():
                print(row)

        elif choice == 5:
            break
        else:
            print("Invalid choice")

# ---------------- CUSTOMER FUNCTIONS ----------------
def register_customer():
    username = input("Enter username: ")
    password = input("Enter password: ")
    try:
        cursor.execute("INSERT INTO customer (username,password) VALUES (?,?)", (username,password))
        conn.commit()
        print("Customer registered successfully!")
    except:
        print("Username already exists!")

def login_customer():
    username = input("Enter username: ")
    password = input("Enter password: ")
    cursor.execute("SELECT * FROM customer WHERE username=? AND password=?", (username,password))
    user = cursor.fetchone()
    if user:
        print("Login successful!")
        customer_menu(user[0])   # user[0] = customer_id
    else:
        print("Invalid credentials!")

def customer_menu(customer_id):
    while True:
        print("\n--- Customer Menu ---")
        print("1. Show Products\n2. Lower Price Products\n3. Higher Price Products\n4. Add to Cart\n5. Show Cart\n6. Exit")
        choice = int(input("Enter choice: "))

        if choice == 1:
            cursor.execute("SELECT * FROM product")
            products = cursor.fetchall()
            for p in products:
                print(p)
            name = input("Enter product name to buy: ")
            cursor.execute("SELECT * FROM product WHERE name=?", (name,))
            item = cursor.fetchone()
            if item:
                qty = int(input("Enter quantity: "))
                if qty > item[3]:
                    print("Sorry, not enough stock!")
                else:
                    value = input("Do you want to add to cart? (y/n): ")
                    if value.lower() == "y":
                        total = qty * item[2]
                        cursor.execute("INSERT INTO cart (customer_id,product_name,price,quantity,total) VALUES (?,?,?,?,?)",
                                       (customer_id,item[1],item[2],qty,total))
                        cursor.execute("UPDATE product SET quantity=quantity-? WHERE id=?", (qty,item[0]))
                        conn.commit()
                        print("Added to cart!")

        elif choice == 2:
            print("Products sorted by lower price:")
            cursor.execute("SELECT * FROM product ORDER BY price ASC")
            for p in cursor.fetchall():
                print(p)

        elif choice == 3:
            print("Products sorted by higher price:")
            cursor.execute("SELECT * FROM product ORDER BY price DESC")
            for p in cursor.fetchall():
                print(p)

        elif choice == 4:
            print("Cart options not needed here, use option 5 to view cart.")

        elif choice == 5:
            cursor.execute("SELECT * FROM cart WHERE customer_id=?", (customer_id,))
            for c in cursor.fetchall():
                print(c)

        elif choice == 6:
            break
        else:
            print("Invalid choice")

# ---------------- MAIN MENU ----------------
while True:
    print("\n=== Main Menu ===")
    print("1. Admin\n2. Customer\n3. Exit")
    choice = int(input("Enter choice: "))

    if choice == 1:
        print("\n1. Register Admin\n2. Login Admin\n3. Back")
        ch = int(input("Enter choice: "))
        if ch == 1:
            register_admin()
        elif ch == 2:
            login_admin()

    elif choice == 2:
        print("\n1. Register Customer\n2. Login Customer\n3. Back")
        ch = int(input("Enter choice: "))
        if ch == 1:
            register_customer()
        elif ch == 2:
            login_customer()

    elif choice == 3:
        print("Exiting... Bye!")
        break
    else:
        print("Invalid choice")
