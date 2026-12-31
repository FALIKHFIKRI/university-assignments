
# Function to add a product
def add_product(product_id, product_name, quantity, price):
    product = {
        'Product ID': product_id,
        'Product Name': product_name,
        'Quantity': quantity,
        'Price': price,
    }
    inventory.append(product)

# Function to update the product details (quantity or price)
def update_product(product_id, new_quantity, new_price):
    for product in inventory:
        if product['Product ID'] == product_id:
            product['Quantity'] = new_quantity
            product['Price'] = new_price
            print(f"Product with ID {product_id} updated successfully.")
            return
    print(f"Product with ID {product_id} not found.")

# Function to view all products in the inventory
def view_inventory():
    if not inventory:
        print("Inventory is empty.")
        return
    for product in inventory:
        print(f"Product ID: {product['Product ID']}, Product Name: {product['Product Name']}, Quantity: {product['Quantity']}, Price: {product['Price']}")

# Function to search for a product
def search_product(product_id):
    for product in inventory:
        if product['Product ID'] == product_id:
            print(f"Product ID: {product['Product ID']}, Product Name: {product['Product Name']}, Quantity: {product['Quantity']}, Price: {product['Price']}")
            return
    print(f"Product with ID {product_id} not found.")

# Function to remove a product from inventory
def remove_product(product_id):
    for i, product in enumerate(inventory):
        if product['Product ID'] == product_id:
            del inventory[i]
            print(f"Product with ID {product_id} removed successfully.")
            return
    print(f"Product with ID {product_id} not found.")


# Initialize the inventory list (it could be a list of dictionaries or tuples)
inventory = []

while True:
    print("\n=== Inventory Management System ===")
    print("1. Add Product")
    print("2. Update Product")
    print("3. View Inventory")
    print("4. Search Product")
    print("5. Remove Product")
    print("6. Exit")
    choice = input("Enter your choice: ")

    if choice == '1':
        product_id = input("Enter Product ID: ")
        product_name = input("Enter Product Name: ")
        quantity = int(input("Enter Quantity: "))
        price = float(input("Enter Price: "))
        add_product(product_id, product_name, quantity, price)
        print("Product added successfully.")

    elif choice == '2':
        product_id = input("Enter Product ID to update: ")
        new_quantity = int(input("Enter new Quantity: "))
        new_price = float(input("Enter new Price: "))
        update_product(product_id, new_quantity, new_price)

    elif choice == '3':
        view_inventory()

    elif choice == '4':
        product_id = input("Enter Product ID to search: ")
        search_product(product_id)

    elif choice == '5':
        product_id = input("Enter Product ID to remove: ")
        remove_product(product_id)

    elif choice == '6':
        print("Exiting...")
        break

    else:
        print("Invalid choice. Please try again.")
