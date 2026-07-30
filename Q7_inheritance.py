class Employee:

    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def work(self):
        print(self.name, "is working")

class Manager(Employee):

    def __init__(self, name, salary, team_size):
        super().__init__(name, salary)
        self.team_size = team_size


    def work(self):
        print(self.name, "is managing a team of", self.team_size, "people")

    

    def give_raise(self, employee, amount):
        employee.salary = employee.salary + amount
        print(employee.name, "received a raise of", amount)


employee1 = Employee("Ali", 50000)
manager1 = Manager("Sara", 100000, 5)
employee1.work()
manager1.work()

manager1.give_raise(employee1, 10000)

print("New salary:", employee1.salary)

