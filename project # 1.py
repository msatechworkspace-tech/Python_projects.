# PROJECT # 1
# Expense tracker. 

expensesList  =[] # list of all expenses
print("Wellcome to Expense Tracker 💸 : keep saving")

while True:
    print("====MENU====")
    print("1. Add Expenses ")
    print("2.View All Expenses ")
    print("3.View Total Amount ")
    print("4.EXIT ")

    choice = int(input("Please Enter Your Choice : " ))
#Add expense 
    if(choice == 1):
       date = input("Please enter date (DD-MM-YYYY):")
       category =  input("Please Enter the Category of Expense:(Food,Travel,purchasing)") 
       description = input("More Details About your Expense: ")
       amount =float(input("Enter The Amount:"))      
    
       expense ={
                "Date" : date,
                "Category" : category,
                "Description" : description,
                "Amount" : amount
        }

       expensesList.append(expense)        
       print(" \n DONE DUDE. Your Expense is added Succesfully.")

#2.view all expenses

    elif (choice == 2):
        if( len(expensesList)== 0):
             print("No Expenses Added.")       
        else:
            print("===== THIS IS YOUR  EXPENSE =======")
            count = 1
            for eachkharcha in expensesList:
                 print(f"Number of Expenses {count} -> {eachkharcha["Date"]}, {eachkharcha["Category"]},{eachkharcha["Description"]},{eachkharcha["Amount"]} ")
                 count = count +1
#3.View all expenses by category:
    elif (choice == 3):
        Total= 0
        for eachkharcha in expensesList:
            Total = Total + eachkharcha["Amount"]

        print(" \n Total Expense =", Total)
#EXIT

    elif(choice == 4):
        print("Thankyou for using Expense Tracker")
        break
    else:
        print("Invalid choice,Try Again")
