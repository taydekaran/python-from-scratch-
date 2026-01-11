word = "powerful"
f = open("demo.txt", "r")

for line in f:
    if word in line:
        print("Found:", line)

f.close()
