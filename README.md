# RESTRO-APP
# 🍽️ RESTRO-APP

A command-line restaurant ordering and billing application built using Python and MySQL.

RESTRO-APP allows customers to browse food categories, select items, manage their cart, and place orders. It automatically generates bills and stores customer orders in a MySQL relational database.

## ✨ Features

- **Dynamic Menu:** Displays food categories and items from the MySQL database.
- **Food Selection:** Select food items using their index numbers.
- **Shopping Cart:** Add, view and remove items.
- **Order Management:** Generates a unique order ID for every order.
- **Customer Details:** Records customer names with their orders.
- **Automated Billing:** Calculates item totals, CGST, SGST and the final amount.
- **MySQL Integration:** Stores orders and individual order items.
- **Order Status:** Maintains order status in the database.

## 🛠️ Technologies Used

- Python
- MySQL
- MySQL Connector/Python
- Git and GitHub

## 📂 Project Structure

```text
RESTRO-APP/
│
├── main.py
├── database.py
├── menudisplayer.py
├── foodchooser.py
├── cartier.py
├── billing.py
├── autocorrect.py
├── populate_menu.py
│
├── screenshots/
│
└── README.md
```

## ⚙️ Installation & Setup

### 1. Clone the repository

```bash
git clone https://github.com/gursimar-2007/RESTRO-APP
cd RESTRO-APP
```

### 2. Install dependencies

```bash
python -m pip install mysql-connector-python
```

### 3. Configure MySQL

Create a MySQL database:

```sql
CREATE DATABASE restaurant_db;
```

Configure your MySQL connection credentials inside `database.py`.

### 4. Populate the menu

Run the menu population script:

```bash
python populate_menu.py
```

Run this only when the menu has not already been populated.

### 5. Start the application

```bash
python main.py
```

## 🗄️ Database Design

The application uses three main relational tables:

| Table | Purpose |
|---|---|
| `menu` | Stores food items, categories and prices |
| `orders` | Stores customer details and order information |
| `order_items` | Stores individual items associated with each order |

Foreign keys connect orders to their respective order items and menu entries.

## 📸 Screenshots

Screenshots demonstrating the application's workflow:
MENU:-
<img width="977" height="765" alt="menu-image" src="https://github.com/user-attachments/assets/30fd396f-b097-420f-b56b-aa496114cacb" />
ORDER-HISTORY SAVER:-
<img width="885" height="403" alt="order-history-image" src="https://github.com/user-attachments/assets/52a8513a-b670-40a3-9dec-6c8f2217b9a7" />
<!-- Add screenshots here -->
BILLING-IMAGE
<img width="715" height="390" alt="billing-image" src="https://github.com/user-attachments/assets/a83a29f0-82b5-432f-ab20-880e2119a456" />
## 🚀 Future Improvements

- Graphical user interface
- Customer order history
- Admin dashboard
- Order status management
- Improved input validation

## 👨‍💻 Author

**Gursimar Singh**

Aspiring Software Engineer | AI & ML Student

---

*Built as a Python and MySQL learning project.*




