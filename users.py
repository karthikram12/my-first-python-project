from transactions import Transactions

class Users:
    def __init__(self, username, user_balance):
        self.username = username
        self.transaction = Transactions()
        self.transaction_logs = []
        self.user_balance = user_balance

    def show_user(self):
        print(f"The user details are {self.username}")

    def add_transaction(self, user_name, transaction_instance, transaction_type, current_balance):
        if transaction_type == "Income":
            self.user_balance = self.transaction.add_income(user_name,transaction_instance, current_balance)
        elif transaction_type == "Food":
            self.user_balance = self.transaction.food_expense(user_name,transaction_instance, current_balance)
        elif transaction_type == "Rent":
            self.user_balance = self.transaction.rent_expense(user_name,transaction_instance, current_balance)
        elif transaction_type == "Investment":
            self.user_balance = self.transaction.inv_expense(user_name,transaction_instance, current_balance)
        return self.user_balance

    def show_user_balance(self, username, current_balance):
        self.transaction.show_balance(username, current_balance)

    def show_user_logs(self):
        print(self.transaction_logs)