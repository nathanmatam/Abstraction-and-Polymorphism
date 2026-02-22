from abc import ABC, abstractmethod

class AbClass(ABC):

    def print(self,x):
        print("passed value is :", x)
    @abstractmethod
    def task(self):
        print("we are inside Absclass task")

class test_class(AbClass):
    def task(self):
        print("we are inside test class task")

test_obj = test_class()
test_obj.task()
test_obj.print(100)

