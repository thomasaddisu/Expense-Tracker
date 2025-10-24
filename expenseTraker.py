from datetime import datetime
import json



def get_time():
    now=datetime.now()
    return now.strftime("%Y-%m-%d %H:%M:%S")

def save_expense():
    with open("expenseTracker.json","w") as file:
        # to save data in json file format
        json.dump(transaction,file)

        # to save data in text fromat file
        # for reason,value in transaction.items():
        #     for money,time in value:
        #         file.write(f"{reason}|{money},{time}\n")
            # file.write(f"{reason}|{value}\n")

def get_total():
    total=0
    for reason,value in transaction.items():
        for money,time in value:
            total+=money
    return total

transaction={}

try:
    with open("expenseTracker.json","r") as file:
        # from a file stored in json format
        transaction=json.load(file)

        for key in transaction:  #a function for change the list format value of json to tuple formate
            transaction[key] = [tuple(entry) for entry in transaction[key]]
        # to load from text file format
        # for line in file:
        #     reason,value=line.strip().split("|")
        #     money,time=value.strip().split(",")
        #     if reason in transaction.keys():
        #         transaction[reason].append((int(money),time))
        #     else:
        #         transaction[reason]=[(int(money),time)]
except FileNotFoundError:
    pass
except json.JSONDecodeError:
    pass
print("-"*80)
print("-"*80)
print(f'{"-"*20}Expense Tracker app by v_empire company{"-"*20}')
print("-"*80)
print("-"*80)
while True:
    print("\nwhat do you want\n" )
    print("   1 for add income \n   2 for add cost\n   3 for see your history\n   other for close ")
    choice=input("enter your choice:")

    # if choice=='1':
    #     income_value=int(input("enter the Income value "))
    #     income_note=input( "description note:").strip()
    #     if income_note in transaction.keys():
    #         transaction[income_note].append((income_value,get_time()))
    #     else:
    #         transaction[income_note]=[(income_value,get_time())]
    #     print(f'\n{"current balance:":15}{get_total()}')
    # elif choice=='2':
    #     cost_value=-int(input("enter the cost value"))
    #     cost_note=input("description note").strip()
    #     if cost_note in transaction.keys():
    #         transaction[cost_note].append((cost_value,get_time()))
    #     else:
    #         transaction[cost_note]=[(cost_value,get_time())]
    #     print(f'\n{"CURRENT BALANCE:":15}{get_total()}')
    if choice == '1':
        try:
            income_value = int(input("Enter the Income value: "))
        except ValueError:
            print("❌ Invalid number. Please enter a valid amount.")
            continue
        income_note=input( "description note:").strip()
        if income_note in transaction.keys():
            transaction[income_note].append((income_value,get_time()))
        else:
            transaction[income_note]=[(income_value,get_time())]
        print(f'\n{"current balance:":15}{get_total()}')

    elif choice == '2':
        try:
            cost_value = -int(input("Enter the cost value: "))
        except ValueError:
            print("❌ Invalid number. Please enter a valid amount.")
            continue

        cost_note=input("description note:").strip()
        if cost_note in transaction.keys():
            transaction[cost_note].append((cost_value,get_time()))
        else:
            transaction[cost_note]=[(cost_value,get_time())]
        print(f'\n{"CURRENT BALANCE:":15}{get_total()}')
    

    elif choice=='3':
        print("\n EXPENSE HISTORY")
        print(f'{"VALUE":<20}{"MONEY":<10}{"TIME":^21}')
        print("-"*51)
        if transaction:
            for reason,value in transaction.items():
                for money,time in value:
                    print(f'{reason:<20}{money:<10}   {time:<21}')
            print(f'\n{"CURRENT BALANCE:":15}{get_total()}')
        else:
            print("No History")
    else:
        break
    
save_expense()




