# SECTION A – Python Basics
# Question 1: Debug the following code
# def calculate_average(numbers):
# total = 0
# for i in numbers:
# total += i
# return total / len(numbers)
# print(calculate_average())

def calculate_average(numbers):
    total = 0
    for i in numbers:
        total += i
    return total / len(numbers)
print(calculate_average([1,2,3]))


# -------------------------------------------------------


# Question 2: Predict the Output
# x = 10
# def update():
# x = x + 5
# update()
# print(x)


x = 10
def update(x):
    x = x + 5
update(x)
print(x)

# .........................................................................
# SECTION B – Python Logic & Data Structures

# Question 3: Wrong Code Correction
# data = {"a": 1, "b": 2, "c": 3}
# for key, value in data:
# print(key, value)

data = {"a": 1, "b": 2, "c": 3}
for key in data:
    print(key,data[key])


# .........................................................................


# Question 4: String / Data Processing
# Write a function that accepts a string and returns a dictionary containing the frequency of each
# character (excluding spaces).
# Input:
# "hello world"
# Output:
# {'h':1, 'e':1, 'l':3, 'o':2, 'w':1, 'r':1, 'd':1}


s="hello world"
d={}
p=" "
for i in s:
    if i != p:
        if i in d:
            d[i]=d[i]+1
        else:
            d[i]=1

print(d)

