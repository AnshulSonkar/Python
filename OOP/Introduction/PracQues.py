# Q1s
# class Car:

#   def __init__(self, brand, model, price):
#     self.brand = brand
#     self.model = model
#     self.price = price

  
#   def display_info(self):
#     print(f"Car: {self.brand} {self.model} | Price: ${self.price:,.2f}")

#   # Apply a discount
#   def apply_discount(self, discount_percent):
#     self.price -= self.price * (discount_percent / 100)


# # --- Example Usage ---
# my_car = Car("Toyota", "Camry", 28500)
# my_car.display_info()  

# my_car.apply_discount(10)
# my_car.display_info() 
# 


# Q2s
# class Student:
    
#     school_name = "Greenwood High"
#     total_students = 0

#     def __init__(self, name, grade):
       
#         self.name = name
#         self.grade = grade
#         Student.total_students += 1

    
#     def get_info(self):
#         return f"{self.name} (Grade {self.grade}) - {Student.school_name}"

   
#     @classmethod
#     def change_school(cls, new_school_name):
#         cls.school_name = new_school_name

    
#     @classmethod
#     def from_string(cls, student_str):
#         name, grade = student_str.split("-")
#         return cls(name, int(grade))



# s1 = Student("Aarav", 10)
# s2 = Student.from_string("Diya-11")

# print(s1.get_info())  
# print(s2.get_info())  

# Student.change_school("Sunrise Academy")

# print(s1.get_info())  
# print(f"Total Students: {Student.total_students}") 
# 


# Q3s
# class Temperature:
#     def __init__(self, celsius):
#         self.celsius = celsius

#     @staticmethod
#     def celsius_to_fahrenheit(celsius):
#         return (9 / 5) * celsius + 32

   
#     def to_fahrenheit(self):
#         return Temperature.celsius_to_fahrenheit(self.celsius)



# temp_f = Temperature.celsius_to_fahrenheit(25)
# print(f"25°C in Fahrenheit is: {temp_f}°F")  

# temp_obj = Temperature(100)
# print(f"100°C in Fahrenheit is: {temp_obj.to_fahrenheit()}°F")  
# 




