# aepy



## Task 1: Python-2-UML

Draw a UML class diagram [1] for the following Python code.

Do not forget about: inheritance relation, association type (e.g., composition), multiplicities, association direction, data types, visibilities, class/instance variables, methods, ...

Make sure your elements in the diagram are well-arranged.

The diagram shall be created with a tool (see e.g., https://www.umlet.com/), not drawn by hand.

Be prepared to modify your solution (e.g., positioning of classes, adding methods, etc) according to our discussions in the PS.

**Deliverables:**

- **`task1.jpg` (or .png or .pdf).**
- **A folder named "src1" containing all source/model files required to (re)create or modify the diagram together with a file "info.txt" that contains the name and version of the used tool, placed in the base folder of the repository.**

```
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
```

[1] https://softwareresearch.net/fileadmin/user_upload/Teaching/WS13/SE_UML_basics-_The_class_diagram.pdf

Задание 1: Из Python в UML

Нарисуй диаграмму классов UML [1] для следующего кода на Python.
Не забудь про: отношения наследования, тип ассоциации (например, композиция), кратности, направление ассоциации, типы данных, видимость, переменные класса/экземпляра, методы и т.д.
Убедись, что элементы на твоей диаграмме аккуратно расположены.
Диаграмма должна быть создана с помощью инструмента (см., например, https://www.umlet.com/), а не нарисована от руки.
Будь готова изменить свое решение (например, расположение классов, добавление методов и т.д.) в соответствии с нашими обсуждениями на практических занятиях (PS).

Результаты (что нужно сдать):

task1.jpg (или .png, или .pdf).

Папка с именем "src1", содержащая все исходные файлы/файлы модели, необходимые для (пере)создания или изменения диаграммы, вместе с файлом "info.txt", содержащим название и версию используемого инструмента, размещенная в корневой папке репозитория.

----------------

## Task 2: UML-2-Python with Type Hints

Implement a small application that can manage users and media elements as discussed in the lecture. Follow the UML design in file uml.jpg.

Use **type hints**. Run `mypy` to check your implementation and the test program. **You shall not get any errors.**

Implementation Details:
* The supported media categories (`supportedMedia`) shall be "CD" and "Book".
* Derive the implementation of all the individual methods from their name (e.g., `addUser` shall add a user to the list of users) such that the applications works.
* The method `show` in CD and Book should print all the properties.

If the UML diagram is not 100% clear, make your own decisions.

Write some code to test your application. Make sure to test all your methods. This test code must be submitted as well.

**Deliverables: **

- **task1.py**
- **task1_mypy.txt** containing the output produced by mypy.



### Note: Optional

Use `Optional` for variables that might not need a value or may become None during run-time.

### Note: forward declarations
It is not allowed to use a class in a type annotation before the class is defined. E.g.,
```
##this is allowed

class C:
  pass

class D:
  def f(c : C):
    pass
```

```
##this is not allowed and will lead to the following exception:
##NameError: name 'D' is not defined
##(for both usages of D)

class C:
  def f(d : D):
    pass  

class D:
  def f(d : D):
    pass
```

Workaround: *specify the class as a string*
```
##this is allowed again: specify the class as a string!

class C:
  def f(d : 'D'):
    pass  

class D:
  def f(d : 'D'):
    pass
```

In python 3.7 and later, you can also solve the problem with this:
`from __future__ import annotations`

