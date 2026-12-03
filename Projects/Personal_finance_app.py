print("Welcome to Expense Tracker 💸💸")
expenseList=[];
while True:
    print("======= MENU ======")
    print("1. Add Expense")
    print("2. View All Expenses")
    print("3. View Total Spending")
    print("4. Exit");
    choice=int(input("Enter your choice (1-4): "))
    if(choice==1):
        date=input("Enter date (DD-MM-YYYY): ")
        cat=input("Enter category (Food, Travel, Shopping, etc): ")
        des=input("Enter short Description: ")
        amount=int(input("enter the amount: "))
        expense={"date":date,"category":cat,"description":des,'amount':amount}
        expenseList.append(expense);
        print("✅ Expense added successfully");
    elif(choice==2):
        count=1
        for i in expenseList:
            print(count,i['date'],i['category'],i['description'],i['amount']);
            count+=1;
    elif(choice==3):
        total=0
        for j in expenseList:
            total= j['amount']+total;
            print("💰 Total Spending: ",total)
    elif(choice==4):
        print("EXIT")
        break;
    else:
        print("Invalid Input")    




