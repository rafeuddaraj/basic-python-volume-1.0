user = {
    "name":"Rafe Uddaraj",
    "nid":"xxxxx",
    "phone":"01xxxxx",
    "balance": 1000,
    "pin":"12345"
}

def getBalance (pin):
    if user["pin"]== pin:
        return user["balance"]
    return "Invalid Pin Number"

# print(getBalance("12345"))
def addBalance (amount,pin):
    if user['pin'] == pin :
        user['balance'] += amount
        return user["balance"]
    return "Invalid pin"

print(addBalance(100,"12345"))

def cashOut (amount, pin) :
    if(user["pin"]==pin) :
        if amount >= user['balance']:
            return "Amount is low"
        user['balance'] -= amount
        return amount
    return "Invalid pin"

print(cashOut(500,"12345"))



while True:
    print("1. Add Money")
    print("2. CashOut")
    print("3. Check Balance")
    print("q. Exit")
    inp = input("Enter option ")
    if(inp=="1") :
        amount = int(input("Enter Amount : "))
        pin = input("Enter your pin")
        res = addBalance(amount, pin)
        print("Add money Success ", res)
    elif(inp=="2") :
        amount = int(input("Enter Amount : "))
        pin = input("Enter your pin")
        res = cashOut(amount, pin)
        print("CashOut money Success ", res)
    elif(inp=="3") :
        pin = input("Enter your pin")
        res = getBalance(pin)
        print("Your Balance is ", res)
    elif inp == "q":
        break