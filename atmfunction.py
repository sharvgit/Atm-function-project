###################### ATM ########################
balance=0
name_of_customers=["rani",'vani','ram ','sita']
passwords=[1234,8907,6789,8906]
account_numbers=[]
def loginprocess():
    print('1.login')
    print('2.create an account')
    return print('3.exit')
def choice_1():
    return input("enter your choice:")
def login():
    username=input("enter your name:")
    if username in name_of_customers:
        password=int(input("enter your password"))
        if password in passwords:
            print("login sucess")
            main()
            
        else:
            print('invalid credrentials') 
    
      
def creationofaccount():
    names=input('enter your name:')
    name_of_customers.append(names) 

    password_1=int(input("enter a password numeric only"))

    passwords.append(password_1)
    import random
    ac_number=random.randint(12850,12860)
    account_numbers.append(ac_number)
    print(f"{names} username")
    print(f"{password_1}  your password:")
    print(f'{ac_number} your account number')
    print("your account created sucessfully")
    print("please enter login details")
    login()
def exit_1():
    return print("THANK YOU GOOD BYE............")    

def atmmenu():
  print('\n ATM FUNCTions')
  print('1.credit')
  print('2.debit')
  print('3.check balance')
  return print('4.exit')
def getchoice():
    return input("enter your choice(1-4):")
def credit():
    amount=float(input("enter an amount to credit:"))
    global balance
    if amount <=0:
        print('enter a possitive number')
    else:
        balance+=amount
        print(f"{amount}  is credited to your account")
    return
def withdraw():
    global balance
    amount=int(input("enter an amount to debit from the account:"))
    if amount<=0:
        print("enter a possitive amount")
    else:
        balance-=amount
        print(f"{amount}.00 debited from your account")
    return
def checkbalance():
    print(f"{balance}.00 rupees your current balance")
def exit_2():
    return print("THANK YOU GOOD BYE........") 


def  intialprocess():
    while True:
        loginprocess()
        option=choice_1()
        if option=='1':
            login()
        if option=='2':
            creationofaccount()
        if  option=='3':
            exit_1()
            break
        else:
            print("invalid chioce")        

     
def main():
    while True:
        atmmenu()
        choice=getchoice()
        if choice=='1':
            credit()
        
        elif choice=='2':
            withdraw()
        
        elif choice=='3':
            checkbalance()

        elif choice=='4':
            exit_2()
            break
        else:
            print("invalid choice please try again")

intialprocess()           
 


               

