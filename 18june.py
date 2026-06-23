""" class employee:
    #default constructor
    def_int_(self):
    self.name="john"
    self.salary=30000
def display(self):
    print("employee name is",self.name)
    print("employee is ",self.salary)
 """

""" class student:
def_init_(self):
self.name="shruti"
self.age=18
def dispLay(self):
    print("student name is",self.name)
    print("age is",self.age)
std=student()
std.display() """


""" class employee:
    def __init__(self,name,salary):
        self.name=name  
        self.salary=salary
    def Display(self):
        print("employee name is",self.name)
        print("salary is",self.salary)
emp=employee("raj",4200)
emp.display() """

##single inheritance
""" class Animal:
    def __init__(self):
        self.name=" " 
    def show(self):
        print(f"animal is{self.name}")
        
class cat(Animal):
    def make_sound(self):
        return "cat sound is meow"
c=cat()
c.name="cat"
print(c.name)
print(c.make_sound())      """       

#multiple inheritance
""" class father:
     def __init__(self):
          self.name="abc"
class mother:
     def __init__(self):
          self.name="xyz"
     def mother(self):
          print(f"mother name is{self.name}")     
class child(father,mother):
     def __init__(self):
          father.__init__(self)
          mother.__init__(self)
          self.cname="pqr"
     def child(self):
          print(f"child name is {self.cname}")  
c=child()
c.father()
c.mother()
c.child()             """
                  
          
 #multilevel         

""" class grandfather:
     def __init__(self):
          self.gname="abc"
     def grandfather(self):
          print(f"grandfather name is",self.gname)      
class father:
     def __init__(self):
          self.name="xyz"
     def father(self):
          print(f"father name is{self.fname}")
class child(father):
     def __init__(self):
          father.__init__(self)
          self.cname="pqr" 
     def child(father): 
          print(f"child name is{self.cname}")
          obj=child()
          obj.grandfather()
          obj.father()
          obj.child()     """        
        











