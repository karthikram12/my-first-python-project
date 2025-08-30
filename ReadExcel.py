from openpyxl import Workbook, load_workbook
from openpyxl.utils import get_column_letter

import transactions
from transactions import Transactions

class ReadExcel:
    def __init__(self):
        pass

    tr = transactions.Transactions()
    wb = Workbook()
    wb = load_workbook("NewFinance.xlsx")
    ws = wb["Sheet1"]
    if "Logs" not in wb.sheetnames:
        ws2 = wb.create_sheet("Logs")
    headings = [cell for cell in next(ws.iter_rows(min_row=1, max_row=1, values_only=True))]
    user_list = {}
    balance_col_index = 2

    def get_user_list(self):
        for row in self.ws.iter_rows(min_row=2, values_only=True):
            user_name = row[0]
            user_data = dict(zip(self.headings[1:], row[1:]))
            self.user_list[user_name] = user_data
        return self.user_list

    def get_current_balance(self, username):
        username_col = self.headings.index('user_name')
        balance_col = self.headings.index('balance')

        for row in self.ws.iter_rows(min_row=2, values_only=True):
            if row[username_col] == username:
                return row[balance_col]

    def update_balance(self, user, balance):
        for row in self.ws.iter_rows(min_row=2):
            cell_username = row[0].value
            if cell_username == user:
                row[self.balance_col_index].value = balance
                break

        self.wb.save("NewFinance.xlsx")

    def update_logs(self):
        log_message = self.tr.get_log_messages()
        column_index = 1
        row = 1
        ws2= self.wb["Logs"]
        while ws2.cell(row=row, column=column_index).value is not None:
            row += 1

        for value in log_message:
            ws2.cell(row=row, column=column_index, value=value)
            row += 1
        self.wb.save("NewFinance.xlsx")
