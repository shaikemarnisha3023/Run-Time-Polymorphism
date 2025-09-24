class teacher():
   def __init__(self,name,age,id,salary):
      self.name=name
      self.age=age
      self.id=id
      self.salary=salary
   def earn(self):
      pass
class student1(teacher):
   def earn(self):
      print("No Money")
class student2(teacher):
   def earn(self):
      print("Has Money")
one=student1
one.earn(teacher)
two=student2
two.earn(teacher)
   

   
