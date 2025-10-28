# Simple function definition 
def greet():
    print("Hello,  welcome to Python! 👋")

greet()

# Function with parameters
def add(a, b):
    return a + b

result = add(10, 5)
print("Sum: ", result)

#  Function with default parameter 
def greet_user(name="Guest"):
    print("Hello ", name)

greet_user("Deepanshu")
greet_user()

# Function returning multiple values 
def calculate(a, b):
    return a+b, a-b, a*b

sum_, diff, prod = calculate(10, 3)
print("Sum: ", sum_)
print("Difference: ", diff)
print("Product: ", prod)
