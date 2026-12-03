balance=int(input("Enter the balance amount: "))
deposit=int(input("Enter the deposit amount: "))
withdraw=int(input("Enter the withdrawal amount: "))
balance+=deposit
balance-=withdraw
print("Final Balance: ",balance)
