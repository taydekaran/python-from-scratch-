# Numeric: int, float, complex
# Sequence Type: string, list, tuple
# Mapping Type: dict
# Boolean: bool
# Set Type: set, frozenset
# Binary Types: bytes, bytearray, memoryview

# x = 50  # int
# x = 60.5  # float
# x = "Hello World"  # string
# x = ["geeks", "for", "geeks"]  # list 
# x = ("geeks", "for", "geeks")  # tuple
# x = {"name": "John", "age": 30}  # dict
# x = True  # bool
# x = {1, 2, 3, 4}  # set
a = 5
print(type(a))

b = 5.0
print(type(b))

c = 2 + 4j
print(type(c))

s = 'Welcome to the Geeks World'
print(s)

# check data type 
print(type(s))

# access string with index
print(s[1])
print(s[2])
print(s[-1])

# List Data Type
# Empty list
a = []

# list with int values
a = [1, 2, 3]
print(a)

# list with mixed values int and String
b = ["Geeks", "For", "Geeks", 4, 5]
print(b)

a = ["Geeks", "For", "Geeks"]
print("Accessing element from the list")
print(a[0])
print(a[2])

print("Accessing element using negative indexing")
print(a[-1])
print(a[-3])

# initiate empty tuple
tup1 = ()

tup2 = ('Geeks', 'For')
print("\nTuple with the use of String: ", tup2)

tup1 = (1, 2, 3, 4, 5)

# access tuple items
print(tup1[0])
print(tup1[-1])
print(tup1[-3])

# initializing empty set
s1 = set()

s1 = set("GeeksForGeeks")
print("Set with the use of String: ", s1)

s2 = set(["Geeks", "For", "Geeks"])
print("Set with the use of List: ", s2)

# OUTPUT:
# Set with the use of String:  {'s', 'o', 'F', 'G', 'e', 'k', 'r'}
# Set with the use of List:  {'Geeks', 'For'}



# initialize empty dictionary
d = {}

d = {1: 'Geeks', 2: 'For', 3: 'Geeks'}
print(d)

# creating dictionary using dict() constructor
d1 = dict({1: 'Geeks', 2: 'For', 3: 'Geeks'})
print(d1)

# output:
# {1: 'Geeks', 2: 'For', 3: 'Geeks'}
# {1: 'Geeks', 2: 'For', 3: 'Geeks'}
d = {1: 'Geeks', 'name': 'For', 3: 'Geeks'}

# Accessing an element using key
print(d['name'])

# Accessing a element using get
print(d.get(3))

# output:
# For
# Geeks


# Truthy and Falsy Values
if 1:
    print("1 is truthy")

if not 0:
    print("0 is falsy")

    # OUTPUT:
# 1 is truthy
# 0 is falsy





