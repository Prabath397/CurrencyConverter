# Currency Converter

print("💱 Welcome to Currency Converter")

# Fixed exchange rates (example)
rates = {
    "USD": 1.0,      # Base currency
    "EUR": 0.9,
    "LKR": 325.0,
    "INR": 83.0,
    "GBP": 0.78
}

print("\nAvailable currencies:", ", ".join(rates.keys()))

while True:
    from_currency = input("\nEnter FROM currency (USD/EUR/LKR/INR/GBP): ").upper()
    to_currency = input("Enter TO currency (USD/EUR/LKR/INR/GBP): ").upper()
    amount = float(input("Enter amount: "))

    if from_currency in rates and to_currency in rates:
        converted = (amount / rates[from_currency]) * rates[to_currency]
        print(f"{amount} {from_currency} = {converted:.2f} {to_currency}")
    else:
        print("❌ Invalid currency code!")

    again = input("Do you want to convert again? (yes/no): ").lower()
    if again != "yes":
        print("Goodbye! 👋")
        break
