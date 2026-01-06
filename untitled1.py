# Assessment 2
import time
print ("\n\tPlease wait, Starting up the Vending Machine...")
time.sleep(2.2) #give the print a loading time 
menu = {"A1": {"ItemName": 'Water', "price": .90},
        "A2": {"ItemName": 'Mountain Dew', "price": 2.40},
        "B1": {"ItemName": 'Snickers',"price": 1.95},
        "B2": {"ItemName": 'Popcorn', "price": 8.00}, 
        "C1": {"ItemName": 'Rani',"price": 2.00},
        "C2": {"ItemName": 'Oman chips', "price": 1.90},
        }

print ('     ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~')
print ("     ||Welcome to my Vending Machine||")
print ('     ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~')

def menu_items(): #displays the menu.

    print("\n\t\t\t       menu")
    print('\n~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~')
    
    for code, details in menu.items():
        
        item_name = details["ItemName"]
        
        item_price = details.get("price") or details.get("price") 
        
        print(f"Number: {code} | Item: {item_name:12} | Price: ${item_price:.2f}") 

    print('~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~')
balance = 0

def cash_insert(): #this inserts cash into ur balance
    global balance #global statements are usually used to operate outside the function
    while True:
        try:
            input_cash = float(input("\nInsert cash (1-100 coins or cash only): "))
        
            if 1 <= input_cash <= 100: 
                balance += input_cash
                print(f"\nYour balance is {balance} aed")
                break
            else:
                print("\nInvalid amount! Please enter cash between 1 and 100.")
        except ValueError:
            print("\nInvalid input. Please enter a number.")

def order(): #this functions' main purpose is for the order taking
    global balance 
    global price
    global item_name
    print ("\n\t\t\t    Please wait...")
    time.sleep(1)
    print ('\n\t   ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~')
    print ('\n\t   -|| Order Process Started ||-')
    print ('\n\t   ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~')
    consumer = input("\nPlease select your item code (Example: A1): ").strip().capitalize() 
    if consumer not in menu:
        print ("\nInvalid Item code. Please try again!")
    item_details = menu[consumer]
    item_name = item_details.get("ItemName")
    
    price = item_details.get("price") or item_details.get("price")
    
    while True:
        try:
            insert_cash = input(f"\nYour current balance is {balance}\n\nWould you like to add money?(Y/N): ").strip().capitalize()
            if insert_cash == 'Y':
                cash_insert() 
                print ("\nProceeding towards payment..")
                time.sleep(1)
                payment() 
                break
                
            elif insert_cash == 'N':
                print (f"\nYour current balance is {balance}aed.")
                print ("\nProceeding towards payment..")
                time.sleep(1)
                payment() 
                break
            
            else:
                print ("\nThat's not a proper input. \n\nPlease try again")
        except ValueError:
            print ("\nThat's not a proper input. \n\nPlease try again")
            
def payment(): #Function for paying 
    global balance
    global price
    global item_name
    
    if balance < price: #calls the function again when user balance is insufficient
        print ("\nYou don't have enough in your balance please insert cash")
        cash_insert()
        
    pay = input("\nPlease confirm your purchase (Y/N): ").strip().capitalize()
        
    if pay == "Y":
        balance = balance - price
        print (f"\nHere's your {item_name}! \nYour current balance is {balance} aed")
        continue_shopping()
        
    elif pay == 'N':
        print ("\n\tPayment cancelled.")
        continue_shopping()

def continue_shopping(): #for continuin got shop
    global balance
    onwards = input("\nWould you like to continue shopping?(Y/N): ").strip().capitalize()
    time.sleep(1)
    
    if onwards == 'Y':
        print ("\n\tProceeding back to menu..")
        time.sleep(1)
        menu_items()
        order()
        
    elif onwards == 'N': 
        print (f"\nThank you for your purchase! \n\nHere's your {balance} aed!")
        time.sleep(1)
    
    else:
        print ("\nThat's not a proper input. \n\nPlease try again")
        continue_shopping() #Recalls the function.

menu_items()
order() 