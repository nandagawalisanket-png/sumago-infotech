#inheritance
class person:
    def __init__(self):
        self.name="shruti"
    
    def display(self):
        print("person name=",self.name)

class student(person):
    def __init__(self):
        person.__init__(self)
        self.sname="xyz"

    def show(self):
        print("student name=",self.sname)
       
s=student()
s.display()
s.show()

#2
class vehical:
    def __init__(self):
        self.name="Bmw"

    def display(self):
        print("vehical name=",self.name)


class car(vehical):
    def __init__(self):
        vehical.__init__(self)
        self.name="scarpio"


    def show (self):
            print("car name",self.name)
c=car()
c.display()
c.show()            