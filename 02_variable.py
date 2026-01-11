x = 5
name = "Samantha"  
print(x)
print(name)
# multiple assignment
a = b = c = 100
print(a, b, c) 
# type conversion
s = "10"  
n = int(s) 
cnt = 5
f = float(cnt)  
age = 25
s2 = str(age)  

print(n)  
print(f)  
print(s2)
# Find DataType of Various Variables
n = 42
f = 3.14
s = "Hello, World!"
li = [1, 2, 3]
d = {'key': 'value'}
bool = True

print(type(n))   
print(type(f)) 
print(type(s))   
print(type(li))     
print(type(d))     
print(type(bool))

# Delete a Variable Using del Keyword
x = 10
print(x) 
del x
# Trying to print x after deletion will raise an error
# print(x)  # Uncommenting this line will raise NameError: name 'x' is not defined

# Swapping Values of Two Variables
a, b = 5, 10
a, b = b, a
print(a, b)

# Counting Characters in a String

word = "Python"
length = len(word)
print("Length of the word:", length)

