from abc import ABC, abstractmethod
class Bankaccount(ABC):
    account_num=5000
    def __init__(self,name):
        self.name=name
        self.account_num=Bankaccount.account_num
        Bankaccount.account_num+=1
        self.balance=0.0
        self.transaction=[]

    def deposit(self,amount):
        if amount>0:
            self.balance+=amount
            self.transaction.append(+amount)
            return self.balance
    @abstractmethod
    def withdraw(self,amount):
        pass
    def get_balance(self):
        return self.balance
    def get_accountnum(self):
        return self.account_num
    def get_transaction(self):
       return self.transaction

class savingaccoount(Bankaccount):
    def __init__(self, name):
        super().__init__(name)
        self.interest_rate=0.01
    def withdraw(self, amount):
        if amount >0:
            if self.balance - amount>100:
                self.balance-=amount
                self.transaction.append(-amount)
                return self.balance
            else:
                print(f"can't make this transaction you balance is :{self.balance}")
        else:
            print("enter right amount")
    def apply_interest(self):
        result=self.balance* self.interest_rate
        self.balance+=result
        self.transaction.append(f"interest add:{result}")
        return self.balance

class checkingaccount(Bankaccount):
    def __init__(self, name,cheque):
        super().__init__(name)
        self.cheque=cheque
    def withdraw(self, amount):
         if amount >0:
            if self.balance - amount>0:
                self.balance-=amount
                self.transaction.append(-amount)
                return self.balance
            else:
                print(f"can't make this transaction you balance is :{self.balance}")
         else:
            print("enter right amount")

s1=savingaccoount("sara")
print(s1.get_accountnum())
print(s1.deposit(5000))
print(s1.withdraw(3000))
print(s1.get_balance())
print(s1.get_transaction())
s2=savingaccoount("mahmoud")
print(s2.get_accountnum())
print(s2.deposit(8000))
print(s2.withdraw(3000))
print(s2.get_balance())
print(s2.get_transaction())