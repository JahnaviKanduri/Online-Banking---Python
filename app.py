# we have imported login
import logging as lg
lg.basicConfig(filename="app.log",level=lg.DEBUG,format="[%(asctime)s - %(levelname)s] - %(message)s")
# OPERATIONS
operations=("1. Balance enquiry\n","2. Withdraw\n","3. Deposite\n","4. Transfer\n","5. History\n","6. Exit\n")
#  ACCOUNTS TABLE
account_details={458513 : 2923 , 12345 : 8901} 
# USERS_TABLE
user_table={458513 : ['Kanduri Jahnavi','31-10-2003',1000] , 12345 : ['Kavya','21-05-2002',1500]}
# TRANSECTION TABLE
transection_table={458513 : [] , 12345 : []}
# CHECKING USER LOGIN
def check_login(account_number:int,pin_number:int):
    if account_number in account_details:
        # PIN VALIDATION
        if account_details[account_number]==pin_number:
            lg.info("User Successfully Login")
            return True ## If it is TRUE it will go to further process
        else:
            lg.warning("Incorrect Login Credentials")
    else:
        lg.warning("User Not Found")
        return False ## If it is FALSE it will not go to further process
# BALANCE ENQUIRY
def balance_enquiry(account_number):
    lg.debug("User in Balance Page")
    if account_number in user_table:
        amount=user_table[account_number][2]
        lg.info(f"{account_number} User Current Amount {amount}")
        print(f"{account_number} User Current Amount {amount}")
    else:
        lg.warning("User Not Found")
        print("User Not Found")
    pass
# WITHDRAW FUNCTION
def withdraw(account_number):
    lg.debug("User in Withdraw Page")
    # if account_number in user_table:
    amount=user_table[account_number][2]
    withdraw_amount=int(input("Please Enter Withdraw Amount: "))
    if amount>=withdraw_amount: 
        user_table[account_number][2] -= withdraw_amount
        lg.info(f"{withdraw_amount} Withdraw Successfully and Current Amount  {user_table[account_number][2]}")
        print(f"{withdraw_amount} Withdraw Successfully and Current Amount  {user_table[account_number][2]}")
    else:
        lg.info("Insufficent Amount")
        print("Insufficent Amount")
    pass
# DEPOSITE FUNCTION
def deposite(account_number):
    lg.debug("User in Deposite Page")
    deposite_amount=int(input("Please Enter Diposite Amount: ")) 
    user_table[account_number][2] += deposite_amount
    lg.info(f"{deposite_amount} Deposite Successfully and Current Amount  {user_table[account_number][2]}")
    print(f"{deposite_amount} Deposite Successfully and Current Amount  {user_table[account_number][2]}")
    pass
# TRANSFER FUNCTION
def transfer(account_number):
    lg.debug("User in Transfer Page")
    transfer_account=int(input("Please Enter Transfer Account Number: "))
    transfer_amount=int(input("Please Enter Transfer Amount: "))
    current_amount=user_table[account_number][2]
    if transfer_account in user_table:
        if transfer_amount <= current_amount:
            # AMOUNT UPDATE IN ACCOUNTS
            user_table[account_number][2] -= transfer_amount
            user_table[transfer_account][2] += transfer_account
            lg.info(f"Receiver Account is {transfer_account} and Amount is {transfer_amount}")
            lg.info(f"{transfer_amount} Transfer Successfully and Current Amount  {user_table[account_number][2]}")
            print(f"{transfer_amount} Transfer  Successfully and Current Amount  {user_table[account_number][2]}")
        else:
            lg.warning("Insufficent Amount")
            print("Insufficent Amount")
    else:
        lg.warning(f"{transfer_account} User Not Found")
        print(f"{transfer_account} User Not Found")
    pass
# HISTORY FUNCTION
def history(account_number):
    lg.debug("User in History Page")
    print("Function Developing Under Processing")
    pass
# EXIT FUNCTION
def exit_fun():
    lg.debug("User in Exit Page")
    print("Successfully Exited From Codegnan Online Banking")
    return True
# SELECT OPERATION
def chose_operation(account_number:int,choice:int):
    val = False
    if choice == 1:
        balance_enquiry(account_number=account_number)
    elif choice==2:
        withdraw(account_number=account_number)
    elif choice == 3:
        deposite(account_number=account_number)
    elif choice == 4:
        transfer(account_number=account_number)
    elif choice == 5:
        history(account_number=account_number)
    elif choice == 6:
        val = exit_fun()
    else:
        print("Invalid Choice , Please Select Between 1-6")
    if val:
        return val
    # error free kosam pass aani ee dhani use chasthamu
    pass


# MAIN FUNCTION
if __name__=="__main__":
    print("WELCOME TO THE ONLINE CODEGNAN BANKING")
    lg.info("WELCOME TO THE ONLINE CODEGNAN BANKING")
    account_number=int(input("Please Enter Account Number: "))
    pin_number=int(input("Please Enter Pin Number: "))
    lg.info(f"user account number is {account_number} and pin is {pin_number}")
    while True:
        if check_login(account_number=account_number,pin_number=pin_number):
            print(*operations)
            lg.info(operations) # lg.info(*operations) #
            choice=int(input("Select Operations(1-6):"))
            exit_fun_val = chose_operation(account_number=account_number,choice=choice)
            if exit_fun_val:
                break
        else:
            lg.warning(f"Login Credentials Incorrect {account_number} and {pin_number}")
            print(f"Login Credentials Incorrect {account_number} and {pin_number}")
            break