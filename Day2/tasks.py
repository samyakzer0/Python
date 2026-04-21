#Task 1

employee_id = int(input("Enter Employee ID: "))
employee_name = input("Enter Employee Name: ")
salary = float(input("Enter Salary: ")) 
is_active = input("Is the employee active? ")


print(employee_id,type(employee_id))
print(employee_name,type(employee_name))
print(salary,type(salary))
print(is_active,type(is_active))


#Task 2

number = int("500")
print(number,type(number))

number2 = float("99.95")
print(number2,type(number2))

str = str(400)
print(str,type(str))

#Task 3
city1 = "Indore"
city2 = "Bhopal"
city1, city2 = city2, city1

#Task 4

variable  = 34
print(variable,type(variable),id(variable))

variable  = "Hi"
print(variable,type(variable),id(variable))

