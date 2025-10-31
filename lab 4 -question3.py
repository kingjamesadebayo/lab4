#James adebayo
#Lab 4
#Question 3


#System Management Tool: cisco
#Life Support System: staying@live!
#Mirco Nuclear Energy Reactor: b00m

def system_management ():
    print("Subsystem Management Tool booting up...")
    password_input = 0
    while password_input < 3:
        password = input("Subsystem Management Tool - Enter Password: ")
        if password == "cisco":
            print("Subsystem Management Tool - Authorization successful...")
            print("Subsystem Management Tool - Checking subsystem...")
            return False
        else:
            print("Subsystem Management Tool - Invalid Password!")
            password += 1
    print(f"Subsystem Management Tool - Access Denied!")
    return False

def life_support():
    print("Life support system booting up...")
    password_attempts = 0
    while password_attempts < 3:
        password = input("Life support system - Enter Password: ")
        if password == "staying@live!":
            print("Life support system - fully operational...")
            return False
        else:
            print("Life support system - Invalid Password!" )
            password_attempts += 1
    print("Life support system - Access Denied!")
    return False

def nuclear_energy_reactor():
    print("Micro Nuclear energy Reactor booting up...")
    password = input("Micro Nuclear energy Reactor - Enter Password: ")
    if password == "bOOm":
        print("micro Nuclear energy Reactor - DANGER: OVERHEATING")
    elif password != "bOOm":
        print("micro Nuclear energy Reactor - Invalid Password!")
    else:
        print("micro Nuclear energy Reactor - Access Denied!")
if __name__ == "__main__":
    life_support()
    nuclear_energy_reactor()