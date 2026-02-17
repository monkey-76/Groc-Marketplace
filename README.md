# 🛒 GROC: THE SMART MARKETPLACE
#### **Official CS50P Final Project Masterpiece**

#### 📺 Video Demo: [Watch the GROC Demo](https://youtu.be/oG4JOlOdqlg?si=GY39w3EhZtUF6YBg)

---

## 📜 Project Provenance & The "Grind"
This repository is a professional, clean-branch export of my final code. To maintain a focused portfolio, the iterative 7-month development history remains in my private academic repository.

**Authenticity Verification:**
I have preserved the original development history, commit timestamps, and iterative "grind" in my private CS50 development repository. You can verify the original source and "blame" history via this permanent read-only commit link:
👉 [**Original CS50 Development History (Commit: 5eafe48)**](https://github.com/code50/215978901/tree/5eafe48379db27d019890902ba2d9cb4718a69ab/project)

---

## 🚀 Overview
GROC is a command-line inventory and purchasing system built with Python. It utilizes a dual-database approach (CSV files) and Object-Oriented Programming (OOP) to manage a seamless flow between Buyers and Sellers.



## The Core Logic Flow

### 1. Authentication and Identity Mapping
The program starts by requesting a User ID.
* **Validation:** The system uses Regular Expressions to ensure the input is a valid numeric ID.
* **Identity Check:** It scans `identifier.csv`. If the ID is found, it determines if the user is a `Buyer` or `Seller`.
* **Sign-Up Logic:** If the ID does not exist, the user is given the choice to create a new profile.

### 2. The Buyer's Experience
When the system identifies a Buyer, it initializes a `Buyer` object.
* **Inventory Browsing:** The buyer is shown the global inventory using the `tabulate` library.
* **Transactional Logic:** The program captures desired quantities and updates the global `inventory.csv`.
* **Persistence:** The system loops through purchases until the user triggers an `EOFError` (Ctrl+D), allowing for a continuous session.

### 3. The Seller's Experience
The `Seller` class handles filtered data views and multi-action menus.
* **Empty Stock State:** Directs new sellers straight to the "Add Product" interface.
* **Active Stock State:** Filters the global database to display only that specific seller's products.
* **Sold-Out Alerts:** Automatically flags zero-quantity items, offering specialized menus for "Restocking" or "Unlisting".

---

## 🛠️ Technical Highlights

### Object-Oriented Programming (OOP)
By separating logic into `Buyer` and `Seller` classes, the code follows the **Single Responsibility Principle**. Each class manages its own interaction with the CSV files.

### Master Data Synchronization
To prevent data loss, the system reads the entire inventory into a list of dictionaries. When a seller modifies their stock, the program updates the specific entry and rewrites the entire file. This ensures that Seller A never accidentally deletes Seller B's items during a write operation.

---

## 📂 File Directory
* `project.py`: Main execution loop and identification logic.
* `buyer.py` & `seller.py`: Core behaviors for user types.
* `test_project.py`: Pytest suite to verify ID validation and user mapping.
* `requirements.txt`: Lists the `tabulate` dependency.
* `identifier.csv` & `inventory.csv`: Persistent data storage.

---
### 🌟 Achievement
Successfully completed as the capstone for **CS50's Introduction to Programming with Python**.The "Grind"
To maintain a professional portfolio, this repository is a clean-branch export of my final code.

Authenticity Verification:
I have preserved the original 7-month development history, commit timestamps, and iterative "grind" in my private academic repository. You can verify the original source and blame-code via this permanent read-only commit link:
👉 Original CS50 Development History (Commit: 5eafe48)

🚀 Overview
GROC is a command-line inventory and purchasing system built with Python. It utilizes a dual-database approach (CSV files) and Object-Oriented Programming (OOP) to manage a seamless flow between Buyers and Sellers.

The Core Logic Flow
1. Authentication and Identity Mapping
The program starts by requesting a User ID.

Validation: The system uses Regular Expressions to ensure the input is a valid numeric ID.

Identity Check: It scans identifier.csv to determine if the user is a Buyer or Seller.

Sign-Up Logic: If the ID does not exist, users can create a new profile, demonstrating a robust "New User" workflow.

2. The Buyer's Experience
When the system identifies a Buyer, it initializes a Buyer object.

Inventory Browsing: Browsing is handled via the tabulate library for a clean UI.

Transactional Logic: The program captures desired quantities and updates the global inventory.csv in real-time.

Persistence: Users can continue shopping until an EOFError (Ctrl+D) is triggered for a clean exit.

3. The Seller's Experience
The Seller class is the most complex component, handling filtered data views and multi-action menus.

Smart Detection: Automatically directs new sellers to the "Add Product" interface.

Filtered Views: Established sellers only see their specific products, not the entire global database.

Sold-Out Alerts: Features specialized menus for "Restocking" or "Unlisting" zero-quantity items.

🛠️ Technical Highlights
Object-Oriented Programming (OOP)
By separating logic into Buyer and Seller classes, the code follows the Single Responsibility Principle. Each class manages its own specific interaction with the CSV data.

Master Data Synchronization
To prevent data loss, the system reads the entire inventory into a list of dictionaries. When a seller modifies stock, the program updates the specific entry and rewrites the file, ensuring "Seller A" never accidentally deletes "Seller B's" items.

📂 File Directory
project.py: Main execution loop and identification logic.

buyer.py & seller.py: Class definitions for user behaviors.

test_project.py: Suite of tests to verify ID validation and mapping.

requirements.txt: Lists the tabulate dependency.

identifier.csv & inventory.csv: Persistent data storage.

🌟 Achievement
Successfully completed as the capstone for CS50's Introduction to Programming with Python.
