class Animal:
    def __init__(self,species,sound):
        self.species=species
        self.sound=sound

    def animal(self):
        return f"(The {self.species} goes {self.sound}!)"
    
dog=Animal("German shepherd","woof")
print(dog.animal())

class Book:
    def __init__(self,title,author,year):
        self.title=title
        self.year=year
        self.author=author
        

    def book(self):
        return f"({self.title} was made in the year {self.year} by {self.author})"
    
book1=Book("THE NDERITU'S","Cedric",2009)
print(book1.book())

from datetime import datetime
today = datetime.today

class BankAccount:
    def __init__(self,ownername,account_number,balance,date_opened=today):
        self.ownername=ownername
        self.date_opened=date_opened
        self.account_number=account_number
        self.balance=balance

    def deposit(self,amount):
        if amount<=0:
            print("Transaction denied")
        else:
            self.balance += amount
            print(f'Ksh. {amount} succeffully added to acc no. {self.account_number}')
            print(f'Updated balance is Ksh. {self.balance}')
            print("insufficient")


    def withdrawal(self,amount):
        if amount<=0:
            print('Transaction denied')
        else:
            self.balance -= amount
            print(f'Ksh. {amount} has succefully been withdrawn from acc no.{self.account_number}')
            print(f"Updated balance is Ksh.{self.balance}")

    def display_info(self):
        print(f"Account_number:{self.account_number}")
        print(f"Owner_name:{self.ownername}")
        print(f"Account balance is {self.balance}")
        print(f"Current time is {self.date_opened}")

account1=BankAccount("Cedric Nderitu",200,80000)
print(account1.withdrawal(1000))

        
        
    

