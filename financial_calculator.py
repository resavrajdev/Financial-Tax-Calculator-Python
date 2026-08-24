def calculate_gst_invoice():
    print("==========================================")
    print("      COMMERCE FINANCIAL INVOICE ENGINE   ")
    print("==========================================")
    
    product_name = input("Enter Product/Service Name: ")
    base_price = float(input("Enter Base Amount (INR): "))
    
    print("\nSelect Standard Tax Slab Category:")
    print("1. Essential Goods (5%)")
    print("2. Standard Items (12%)")
    print("3. Electronics & Professional Services (18%)")
    print("4. Luxury Goods (28%)")
    
    choice = input("Select Category (1-4): ")
    
    # Mapping slab choices to tax rates
    gst_rates = {'1': 5.0, '2': 12.0, '3': 18.0, '4': 28.0}
    applied_rate = gst_rates.get(choice, 18.0)
    
    # Financial Calculations
    total_tax = (base_price * applied_rate) / 100
    cgst = total_tax / 2
    sgst = total_tax / 2
    final_amount = base_price + total_tax
    
    # Output Invoice Breakdown
    print("\n---------------- INVOICE BREAKDOWN ----------------")
    print(f"Item / Service    : {product_name}")
    print(f"Base Amount       : INR {base_price:,.2f}")
    print(f"Applied GST Rate  : {applied_rate}%")
    print(f"CGST (Central)    : INR {cgst:,.2f}")
    print(f"SGST (State)      : INR {sgst:,.2f}")
    print(f"Total Tax Payable : INR {total_tax:,.2f}")
    print(f"Final Payable     : INR {final_amount:,.2f}")
    print("---------------------------------------------------")

# Run the function
if __name__ == "__main__":
    calculate_gst_invoice()
