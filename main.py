from transactions import Transactions
from users import Users
from authentication import Authentication
from openpyxl import load_workbook, Workbook
from openpyxl.utils import get_column_letter
from ReadExcel import ReadExcel

tr = Transactions()
auth = Authentication()
user_list = ReadExcel()

users = {}

users = user_list.get_user_list()
user_name_input = ''

while True:
    user_name_input = input("Enter your Username:")
    authenticate_result = auth.user_name_check_func(user_name_input, users)
    if authenticate_result is not None:
        break
    else:
        print("Your username is not valid. Enter correct username")


user_current_balance = float(user_list.get_current_balance(user_name_input))
print(user_current_balance)
users[user_name_input] = Users(user_name_input, user_current_balance)

expense_instance_flag = True
transaction_type_flag = True
while transaction_type_flag:
    transaction_type = input("Do you want to enter Income or Expenditure")
    match transaction_type:
        case "Income":
            income_instance = float(input("Enter the income amount:"))
            user_current_balance = users[user_name_input].add_transaction(user_name_input, income_instance, transaction_type, user_current_balance)
            print(f"The current balance is {user_current_balance} and type is {type(user_current_balance)}")
        case "Expenditure":
            while expense_instance_flag:
                expense_instance = input("Enter the expenditure type i.e Food, Rent or Investment:")
                match expense_instance:
                    case "Food":
                        food_instance = float(input("Enter the amount spent for food:"))
                        user_current_balance = users[user_name_input].add_transaction(user_name_input, food_instance, expense_instance, user_current_balance)
                    case "Rent":
                        rent_instance = float(input("Enter the amount given for rent:"))
                        user_current_balance = users[user_name_input].add_transaction(user_name_input, rent_instance, expense_instance, user_current_balance)
                    case "Investment":
                        inv_instance = float(input("Enter the total amount invested:"))
                        user_current_balance = users[user_name_input].add_transaction(user_name_input, inv_instance, expense_instance, user_current_balance)
                    case _:
                        print("Enter correct value for expense: Food, Rent or Investment")
                        continue
                expense_instance_flag_input = input("Do you want to add another Expenditure type? [Y/N]")
                if expense_instance_flag_input == "Y":
                    continue
                elif expense_instance_flag_input == "N":
                    expense_instance_flag = False
                    break
        case _:
            print("Enter correct value for Transaction Type: Income or Expenditure")
            continue
    transaction_type_flag_input = input("Do you want to add another Transaction Type? [Y/N]")
    if transaction_type_flag_input == "Y":
        continue
    elif transaction_type_flag_input == "N":
        transaction_type_flag = False
        break
show_balance_flag = input("Do you want to show balance [Y/N]:")
if show_balance_flag == "Y":
    users[user_name_input].show_user_balance(user_name_input, user_current_balance)
else:
    print("Thanks")

user_list.update_balance(user_name_input, user_current_balance)
user_list.update_logs()