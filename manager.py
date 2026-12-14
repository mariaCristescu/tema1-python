Python 3.10.11 (tags/v3.10.11:7d4cc5a, Apr  5 2023, 00:38:17) [MSC v.1929 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license()" for more information.
class Employee:
    """Common base class for all employees"""
    emp_count = 0

    def __init__(self, name, salary):
        self.name = name
        self.salary = salary
        self.tasks = {}
        Employee.emp_count += 1

    def display_emp_count(self):
        """Displays the number of employees"""
        print(f"Total number of employee(s) is {Employee.emp_count}")

    def display_employee(self):
        print("Name : ", self.name, ", Salary: ", self.salary)

    def __del__(self):
        Employee.emp_count -= 1

    def update_salary(self, new_salary):
        self.salary = new_salary

    def modify_task(self, task_name, status="New"):
        self.tasks[task_name] = status

    def display_task(self, status):
        print(f"Taskuri cu statusul {status}")
        for name in self.tasks.keys():
            if self.tasks[name] == status:
                print(name)

                
class Manager(Employee):
    mgr_count = 0

    def __init__(self, name, salary, task, position, department):
        # Apelam constructorul clasei
        super().__init__(name, salary)
        self.position = position
        self.department = department
        self.tasks[task] = "New"

        # Incrementam numarul de manageri
        Manager.mgr_count += 1

    def __del__(self):
        Manager.mgr_count -= 1
        Employee.emp_count -= 1

    def display_employee(self):
        # X = 11 => X%6= 5 afisez doar valorile de taskuri
        print("Valorile de taskuri:", list(self.tasks.values()))

        
emp1 = Employess("Alin", 5000)
Traceback (most recent call last):
  File "<pyshell#4>", line 1, in <module>
    emp1 = Employess("Alin", 5000)
NameError: name 'Employess' is not defined. Did you mean: 'Employee'?
>>> emp1 = Employee("Alin", 5000)
>>> emp2 = Employee("Maria", 6200)
>>> # Y = 9 deci voi crea un obbiect Manager si un task
>>> mgr1 = Manager(
...     name="Andrei",
...     salary=9500,
...     task="Analiza cerintei",
...     position="Team leader",
...     department="EchipaE46_Cristescu_Maria_Iulia"
...     )
>>> print("Manager")
Manager
>>> mgr1.display_employee()
Valorile de taskuri: ['New']
>>> print("\nEmployee")

Employee
>>> emp1.dispaly_eployee()
Traceback (most recent call last):
  File "<pyshell#18>", line 1, in <module>
    emp1.dispaly_eployee()
AttributeError: 'Employee' object has no attribute 'dispaly_eployee'. Did you mean: 'display_employee'?
>>> emp1.display_employee()
Name :  Alin , Salary:  5000
>>> emp2.display_employee()
Name :  Maria , Salary:  6200
>>> print("\n numar angajati: ")

 numar angajati: 
>>> ptint("emp1.emp_count = ", emp1.emp_count)
Traceback (most recent call last):
  File "<pyshell#22>", line 1, in <module>
    ptint("emp1.emp_count = ", emp1.emp_count)
NameError: name 'ptint' is not defined. Did you mean: 'print'?
>>> print("emp1.emp_count = ", emp1.emp_count)
emp1.emp_count =  3
>>> print("mgr1.emp_count = ",mgr1.emp_count)
mgr1.emp_count =  3
