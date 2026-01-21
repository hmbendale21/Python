class bankaccount:
    def __init__(self , balance):
        self.__balance = balance 

    def deposit(self , amount):
        if amount > 0:
            self.__balance += amount
            print ("deposit successfull")
        else:
            print ("invalid amount")

    def withdraw(self , amount):
        if amount <= self.__balance:
            self.__balance -= amount
            print ("withdraw successfull")
        else:
            print ("insufficient balance")

    def get_balance(self):
        return self.__balance        

acc = bankaccount(1000)
acc.deposit(600)
acc.withdraw(500)
print (acc.get_balance())