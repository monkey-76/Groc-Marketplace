# GROC: THE SMART MARKETPLACE

#### Video Demo: https://youtu.be/oG4JOlOdqlg?si=GY39w3EhZtUF6YBg

#### Description:
GROC is a command-line inventory and purchasing system built with Python. It utilizes a dual-database approach (CSV files) and Object-Oriented Programming (OOP) to manage a seamless flow between Buyers and Sellers.






## The Core Logic Flow

### 1. Authentication and Identity Mapping
The program starts by requesting a User ID.
- **Validation:** The system uses Regular Expressions to ensure the input is a valid numeric ID.
- **Identity Check:** It scans `identifier.csv`. If the ID is found, it determines if the user is a `Buyer` or `Seller`.
- **Sign-Up Logic:** If the ID does not exist, the user is given the choice to create a new profile. This demonstrates a robust "New User" workflow.



### 2. The Buyer's Experience
When the system identifies a Buyer, it initializes a `Buyer` object.
- **Inventory Browsing:** The buyer is immediately shown the global inventory using the `tabulate` library.
- **Transactional Logic:** The buyer selects items by their unique `i_id`. The program captures the desired quantity and updates the global `inventory.csv`.
- **Persistence:** The system is designed to loop through purchases until the user triggers an `EOFError` (Ctrl+D), allowing for a continuous shopping session.

### 3. The Seller's Experience
The `Seller` class is the most complex part of the system, handling filtered data views and multi-action menus.
- **Empty Stock State:** If a new seller logs in, the program detects the lack of inventory and directs them straight to the "Add Product" interface.
- **Active Stock State:** For established sellers, the system filters the global database to display only their products.
- **Sold-Out Alerts:** A key feature of GROC is the automatic detection of zero-quantity items. If a seller has sold-out products, the system flags these specifically, offering specialized menus for "Restocking" or "Unlisting" to keep the marketplace clean.



## Technical Highlights

### Object-Oriented Programming (OOP)
By separating logic into `Buyer` and `Seller` classes, the code follows the **Single Responsibility Principle**. Each class manages its own interaction with the CSV files.

### Master Data Synchronization
To prevent data loss, the system reads the entire inventory into a list of dictionaries. When a seller modifies their stock, the program updates the specific entry and rewrites the entire file. This ensures that Seller A never accidentally deletes Seller B's items during a write operation.

### Graceful Termination
The program implements custom `try-except` blocks for `EOFError`. This ensures that when a user is finished, they can exit cleanly with a "Thank you" message, providing a polished user experience.

## Files
- `project.py`: Contains the main execution loop and user identification logic.
- `buyer.py` & `seller.py`: Define the behavior of the two user types.
- `test_project.py`: Contains a suite of tests to verify ID validation and user mapping.
- `requirements.txt`: Lists the `tabulate` dependency.
- `identifier.csv` & `inventory.csv`: The persistent data storage for the marketplace.
