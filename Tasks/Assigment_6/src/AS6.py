from abc import ABC, abstractmethod

class MainComponent:
  def __init__(self):
    self.elements = []

  def add(self, e):
    self.elements.append(e)

  def display(self):
    for e in self.elements:
      print(e)

class Element(ABC):

  aClassAttribute = ["A","B"]

  def __init__(self, name, secret):
    self.name = name
    self._secret = secret

  @abstractmethod
  def show(self):
    print("hi")
    
  def __aMethod(self, a, b):
    return a * 2 + b

class Sub(Element):
  def __init__(self, name, secret, strParam1, strParam2):
    super().__init__(name, secret)
    self.__p = strParam1
    self.container = Container(strParam1, strParam2)

  def show(self):
    super().show()
    print("my secret is: " + self._secret)

  def __repr__(self):
    return "{}: {}".format(self.name,self.container)

class Container:
  def __init__(self, s1, s2):
    self.s1 = s1
    self.s2 = s2

  def clear(self):
    self.s1 = None
    self.s2 = None
    return True

  def __repr__(self):
    return "{} {}".format(self.s1, self.s2)


mgr = MainComponent()
c1 = Sub("C1", "Sc1", "Px", "Py")
c2 = Sub("C2", "Sc2", "Pu", "Pv")
mgr.add(c1)
mgr.add(c2)

mgr.display()

print(c1.aClassAttribute)

print(c1.container)
print(c2.container)

c1.show()
c2._Element__aMethod(1,2)