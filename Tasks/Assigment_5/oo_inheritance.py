### Assignment oo_inheritance ###

# s123456_s56789, YourLastname1_YourLastname2       ##TODO

####### IMPORTANT #######

# Make sure your document doesn't contain any syntax error and contains all procedures

#########################



# Implement the whole functionality for this assignment in this file!
# Modify and add to the provided code!

class Account:
  def __init__ (self, owner:str):
    self.owner = owner
    self.__balance = 0.0  
  
  @property  
  def balance(self):
    return self.__balance
    
  def deposit(self, amount = 0):
    if amount > 0:
      self.__balance = self.__balance + amount
    else:
      pass
  
  def withdraw(self, amount):
    if amount> 0 :
      self.__balance = self.__balance - amount
      
  @staticmethod
  def transfer(amount, fromAccount, toAccount):
      fromAccount.withdraw(amount)
      toAccount.deposit(amount)
      
  def __str__(self):
    return f"Account von {self.owner}, Kontostand: {self.__balance}"

class StudentAccount(Account):
  def withdraw(self, amount):
    if self.balance >= amount:
      super().withdraw(amount)
    else:
      raise Exception(("nicht genug Geld"))
  
  
a1 = Account("A")
a2 = Account("B")
a1.deposit(100)
a2.withdraw(100)
print(a1)
print(a2)
Account.transfer(600, a1, a2)
print(a1)
print(a2)

print(a1.owner)
print(a1.balance)

#a1.balance = 999   ##this should not be allowed!

s1 = StudentAccount("S")
s1.deposit(100)

try:
  Account.transfer(500000, s1, a1)
except:
  print("Fehler") ##TODO where should the error message come from?
print(s1)
print(a1)

    
'''
##################### Demo ############

a1 = Account("A")
a2 = Account("B")
a1.deposit(100)
a2.withdraw(100)
print(a1)
print(a2)
Account.transfer(600, a1, a2)
print(a1)
print(a2)

print(a1.owner)
print(a1.balance)

#a1.balance = 999   ##this should not be allowed!

s1 = StudentAccount("S")
s1.deposit(100)

try:
  Account.transfer(500000, s1, a1)
except:
  print("Fehler") ##TODO where should the error message come from?
print(s1)
print(a1)
'''


## Но когда ты добавляешь метод __str__, ты говоришь Питону: "Если кто-то захочет напечатать этот объект через print(), не показывай адрес, а покажи вот эту красивую строчку".Как только ты его добавишь, print(a1) автоматически обратится к __str__ и выведет понятный текст, который ты там прописала.

## Декоратор @staticmethod говорит Питону: "Этому методу не нужен self. Он работает как обычная, самостоятельная функция, просто мы поселили её внутри класса для порядка