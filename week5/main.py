from utils import calculate_total, print_receipt

# Get user input
customer = input("Customer name: ")
coffee = int(input("Coffee quantity: "))
tea = int(input("Tea quantity: "))
sandwich = int(input("Sandwich quantity: "))

# Calculate total
total = calculate_total(coffee, tea, sandwich)

# Print receipt
print_receipt(customer, coffee, tea, sandwich, total)``