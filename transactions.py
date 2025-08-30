class Transactions:

    def __init__(self):
        pass

    transaction_logs = []
    total_income = 0
    total_expenditure = 0
    transaction_message = ''

    def add_income(self, user_name, income_instance, current_balance):
        self.total_income += income_instance
        current_balance += income_instance
        self.transaction_logs.append(f"{user_name} entered the income of {income_instance}"  \
                                     f" and the current balance is {current_balance}")
        return current_balance

    def food_expense(self, user_name, food_expense_amount, current_balance):
        self.total_expenditure += food_expense_amount
        current_balance -= food_expense_amount
        self.transaction_logs.append(f"{user_name} entered the expenditure of {food_expense_amount}"  \
                                     f" and the current balance is {current_balance}")
        return current_balance

    def rent_expense(self, user_name, rent_amount, current_balance):
        self.total_expenditure += rent_amount
        current_balance -= rent_amount
        self.transaction_logs.append(f"{user_name} entered the expenditure of {rent_amount}"  \
                                     f" and the current balance is {current_balance}")
        return current_balance

    def inv_expense(self, user_name, investment_amount, current_balance):
        self.total_expenditure += investment_amount
        current_balance -= investment_amount
        self.transaction_logs.append(f"{user_name} entered the investment of {investment_amount}"  \
                                     f" and the current balance is {current_balance}")
        return current_balance

    def show_balance(self, username, current_balance):
        print(f"The current balance for {username} in the account is {current_balance}")

    def get_log_messages(self):
        return self.transaction_logs