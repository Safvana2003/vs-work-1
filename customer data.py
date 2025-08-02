class Customer:
  def __init__(self, name, gender, income):
    self.name = name
    self.gender = gender
    self.income = income
  def display(self):
    print(f"Name: {self.name}, Gender: {self.gender}, Income: {self.income}")

#Create an object
customer1 = Customer("Rony", "Male", 45000)
customer2 = Customer("Dona", "Female", 32000)
customer1.display()
customer2.display()