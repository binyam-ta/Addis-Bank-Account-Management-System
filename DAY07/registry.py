from Account import Account


class AccountRegistry:

    def __init__(self):
        self.by_number = {}
        self.order = []

    def add(self, account):

        self.by_number[account.account_number] = account
        self.order.append(account.account_number)

    def find(self, number):

        return self.by_number.get(number)

    def list_all(self):

        accounts = []

        for number in self.order:
            accounts.append(
                self.by_number[number]
            )

        return accounts