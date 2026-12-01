name=input("Enter costumer name: ")
balance=float(input("Enter initial balance: "))
amount=float(input("Enter amount to deposit/withdraw: "))
choice=input("Enter choice (deposit/withdraw): ")

if choice=="deposit":
    balance+=amount
    print("Amount deposited successfully.")
elif choice=="withdraw":
    if amount>balance:
        print("Insufficient balance.")
    else:
        balance-=amount
        print("Amount withdrawn successfully.")

print("Customer Name:", name)
print("Current Balance:", balance)
print("Transaction completed.")