#  Shop Management System (Python + SQLite)

# Overview
Ye ek **Command Line Based Shop Management System** hai jo Python aur SQLite database ka use karta hai.  
Is project ka main purpose ek simple **shop application** banana hai jisme **Admin aur Customer dono role** hote hain.  

- Admin→ Products ko add, update, remove aur display kar sakta hai.  
- Customer→ Products dekh sakta hai, unhe cart me add kar sakta hai aur apna cart view kar sakta hai.  

---

 📂 Project Structure And Output


C:\Users\Yogesh Borse\Desktop\Amezon>py Amezonshop.py

=== Main Menu ===
1. Admin
2. Customer
3. Exit
Enter choice: 1

1. Register Admin
2. Login Admin
3. Back
Enter choice: 1
Enter username: yogesh
Enter password: Yogesh123
Admin registered successfully!

=== Main Menu ===
1. Admin
2. Customer
3. Exit
Enter choice: 1

1. Register Admin
2. Login Admin
3. Back
Enter choice: 2
Enter username: yogesh
Enter password: Yogesh144
Invalid credentials!

=== Main Menu ===
1. Admin
2. Customer
3. Exit
Enter choice: 2

1. Register Customer
2. Login Customer
3. Back
Enter choice: 2
Enter username: yogesh
Enter password: Yogesh123
Invalid credentials!

=== Main Menu ===
1. Admin
2. Customer
3. Exit
Enter choice: 1

1. Register Admin
2. Login Admin
3. Back
Enter choice: 1
Enter username: s
Enter password: s
Admin registered successfully!

=== Main Menu ===
1. Admin
2. Customer
3. Exit
Enter choice: 1

1. Register Admin
2. Login Admin
3. Back
Enter choice: w
Traceback (most recent call last):
  File "C:\Users\Yogesh Borse\Desktop\Amezon\Amezonshop.py", line 198, in <module>
    ch = int(input("Enter choice: "))
ValueError: invalid literal for int() with base 10: 'w'

C:\Users\Yogesh Borse\Desktop\Amezon>py Amezonshop.py

=== Main Menu ===
1. Admin
2. Customer
3. Exit
Enter choice: 1

1. Register Admin
2. Login Admin
3. Back
Enter choice: 2
Enter username: s
Enter password: s
Login successful!

--- Admin Menu ---
1. Add Product
2. Remove Product
3. Update Product
4. Display Products
5. Exit
Enter choice: 1
Enter product name: Apple
Enter price: 20
Enter quantity: 100
Product added successfully!

--- Admin Menu ---
1. Add Product
2. Remove Product
3. Update Product
4. Display Products
5. Exit
Enter choice: 4
(1, 'Apple', 20, 100)

--- Admin Menu ---
1. Add Product
2. Remove Product
3. Update Product
4. Display Products
5. Exit
Enter choice: 1
Enter product name: banana
Enter price: 30
Enter quantity: 24
Product added successfully!

--- Admin Menu ---
1. Add Product
2. Remove Product
3. Update Product
4. Display Products
5. Exit
Enter choice: 4
(1, 'Apple', 20, 100)
(2, 'banana', 30, 24)

--- Admin Menu ---
1. Add Product
2. Remove Product
3. Update Product
4. Display Products
5. Exit
Enter choice: 1
Enter product name: milk
Enter price: 28
Enter quantity: 102
Product added successfully!

--- Admin Menu ---
1. Add Product
2. Remove Product
3. Update Product
4. Display Products
5. Exit
Enter choice: 4
(1, 'Apple', 20, 100)
(2, 'banana', 30, 24)
(3, 'milk', 28, 102)

--- Admin Menu ---
1. Add Product
2. Remove Product
3. Update Product
4. Display Products
5. Exit
Enter choice: 5

=== Main Menu ===
1. Admin
2. Customer
3. Exit
Enter choice: 2

1. Register Customer
2. Login Customer
3. Back
Enter choice: 1
Enter username: a
Enter password: a
Customer registered successfully!

=== Main Menu ===
1. Admin
2. Customer
3. Exit
Enter choice: 2

1. Register Customer
2. Login Customer
3. Back
Enter choice: 2
Enter username: a
Enter password: a
Login successful!

--- Customer Menu ---
1. Show Products
2. Lower Price Products
3. Higher Price Products
4. Add to Cart
5. Show Cart
6. Exit
Enter choice: 1
(1, 'Apple', 20, 100)
(2, 'banana', 30, 24)
(3, 'milk', 28, 102)
Enter product name to buy: 2

--- Customer Menu ---
1. Show Products
2. Lower Price Products
3. Higher Price Products
4. Add to Cart
5. Show Cart
6. Exit
Enter choice: 3
Products sorted by higher price:
(2, 'banana', 30, 24)
(3, 'milk', 28, 102)
(1, 'Apple', 20, 100)

--- Customer Menu ---
1. Show Products
2. Lower Price Products
3. Higher Price Products
4. Add to Cart
5. Show Cart
6. Exit
Enter choice: 1
(1, 'Apple', 20, 100)
(2, 'banana', 30, 24)
(3, 'milk', 28, 102)
Enter product name to buy: Apple
Enter quantity: 5
Do you want to add to cart? (y/n): n

--- Customer Menu ---
1. Show Products
2. Lower Price Products
3. Higher Price Products
4. Add to Cart
5. Show Cart
6. Exit
Enter choice: 1
(1, 'Apple', 20, 100)
(2, 'banana', 30, 24)
(3, 'milk', 28, 102)
Enter product name to buy: Apple
Enter quantity: 3
Do you want to add to cart? (y/n): y
Added to cart!

--- Customer Menu ---
1. Show Products
2. Lower Price Products
3. Higher Price Products
4. Add to Cart
5. Show Cart
6. Exit
Enter choice: 5
(1, 1, 'Apple', 20, 3, 60)

--- Customer Menu ---
1. Show Products
2. Lower Price Products
3. Higher Price Products
4. Add to Cart
5. Show Cart
6. Exit
Enter choice: 4
Cart options not needed here, use option 5 to view cart.

--- Customer Menu ---
1. Show Products
2. Lower Price Products
3. Higher Price Products
4. Add to Cart
5. Show Cart
6. Exit
Enter choice: 5
(1, 1, 'Apple', 20, 3, 60)

--- Customer Menu ---
1. Show Products
2. Lower Price Products
3. Higher Price Products
4. Add to Cart
5. Show Cart
6. Exit
Enter choice: 6

=== Main Menu ===
1. Admin
2. Customer
3. Exit
Enter choice:
