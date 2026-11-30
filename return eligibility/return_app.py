def is_return_eligible(days):
    return 0 <= days <= 7
def main():
    customer = input("Enter customer name: ")
    product = input("Enter product name: ")
    days = int(input("Enter days since delivery: "))
    if is_return_eligible(days):
        status = "Eligible for return"
    else:
        status = "Not eligible for return"
    print("\nCustomer Name:", customer)
    print("Product Name:", product)
    print("Days Since Delivery:", days)
    print("Return Status:", status)
if __name__ == "__main__":
    main()