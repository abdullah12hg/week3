# Function to calculate the total bill
def calculate_total(coffee, tea, sandwich):
    COFFEE_PRICE = 8.50
    TEA_PRICE = 6.00
    SANDWICH_PRICE = 12.00

    total = (coffee * COFFEE_PRICE) + (tea * TEA_PRICE) + (sandwich * SANDWICH_PRICE)

    return total




# Function to print the receipt
def print_receipt(customer, coffee, tea, sandwich, total):
    print("\n===== RECEIPT =====")
    print(f"Customer: {customer}")
    print(f"Coffee: {coffee}")
    print(f"Tea: {tea}")
    print(f"Sandwich: {sandwich}")
    print("-------------------")
    print(f"Total = RM {total:.2f}")