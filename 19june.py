#hierarchical       
""" class father:
     def __init__(self):
          self.name="xyz"
     def father(self):
          print(f"father name is {self.fname}")
class child1(father):
     def __init__(self):
          father.__init__(self)
          self.cname="pqr" 
     def child(self): 
          print(f" first child name is {self.cname}")
class child2(father):
     def __init__(self):
          father.__init__(self)
          self.cname="pqr" 
     def child(self): 
          print(f" second child name is {self.cname}")
c1=child1()
c1.child()
c1.father()

c2=child2()
c2.child()
c2.father() """

#hybrid
""" class School:
  def __init__(self):
     print("this is school class method")
    
class student1(School):
   def show1(self):
      print("this is student first method")

class student2(School):
   def show2(self):
      print("this is student second method")     

class student3(student1,School):
   def show3(self):
      student2.show2(self)
      print("this is student third method")  


s=student3()
s.School()
s.show1()
s.show3() """

#polymorphism
""" class vehical:
    def Dispaly(self):
        print("calss vehical method")
class Bus(vehical):
    def Display(self):
        super().Display()
        print("bus is road transpoart mode vehical")  
b=Bus()
b.Dispaly()             """

#encapsulation
""" class parent:
    def __init__(self):
        self.__a=10#private
        self._b=15 #protected
         
    def Details(self): 
        print("value of a in parent class is",self.__a)
        print("value of b in parent class",self._b)

class child(parent):  
    def __init__(self):
        super(). __init__()
    def show(self):
     print("value  of b child class is",self._b)     


obj=child()
obj.Details()
obj.show()     
print(obj._b)

 """

""" #data abtraction
#@decorator,name


from abc import ABC,abstractmethod
class vehical(ABC):
    def __init__(self):
        self.model_name="creta"
        self.year=2000
    @abstractmethod
    def details(self):
        pass
class car(vehical):
    def __init__(self):
        super().__init__()

    def details(self):
        print("model name is",self.model_name)
        print("year is",self.year)

c=car()
c.details()                    """


