# try:
#     a = int(input("Enter number: "))
#     b = int(input("Enter number: "))
#     print(a / b)

# except ZeroDivisionError:
#     print("Division by zero error")

# except ValueError:
#     print("Enter only numbers")



# try:
#     f = open("demo.txt", "r")
#     print(f.read())

# except:
#     print("File not found")

# finally:
#     print("Program ended")

# age = int(input("Enter age: "))

# if age < 18:
#     raise Exception("Not eligible to vote")

# print("Eligible to vote")
# try:
#     marks = int(input("Enter marks: "))

#     if marks < 0 or marks > 100:
#         raise Exception("Invalid marks")

#     print("Marks accepted")

# except Exception as e:
#     print(e)
