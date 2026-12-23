'''
def sum(a, b):
    return a + b
'''

'''def generate_user(name, age, status = True):
    pass

generate_user("Pedro", 20) #Positional
generate_user(name = "Pedro", age = 20) #Named
generate_user(age = 20, name = "Pedro") #Named, diferent position
'''

# DEFAULT VALUES

'''def greeting(name, greet = "Hello"):
    return f"{greet}, {name}"

greeting("Pedro") # Hello, Pedro
greeting("Pedro", "Welcome") # Welcome, Pedro
greeting("Pedro", greet = "Hi") # Hi, Pedro
'''

# *args & **kwargs

'''
*args: Captures extra positional arguments in a tuple
**kwargs: Captures extra named arguments in a dictionary

def sum_all(*args):
    tot = 0
    for x in args:
        tot += x
    return tot

sum_all(1,2,3) # 6
sum_all(1,2,3,4,5) # 15

def info(**kwargs):
    for key, value in kwargs:
        print(f"{key}: {value}")

info(name = "Pedro", age = 20)
'''

# LAMBDA

'''power = lambda x: x*x
print(power(5))
'''

# PRACTICE

# 1: Create the function profile(name, age, city = "unknown", status = True) and test all the possible calls

'''def profile(name, age, city = "unknown", status = True):
    print(f"Name: {name}; age: {age}; city: {city}; status: {status}")

profile("Pedro", 20)
profile("Pedro", 20, "Brasilia")
profile("Pedro", 20, "Brasilia", False)
profile("Pedro", 20, status = False)
profile(name = "Pedro", age = 20, city = "Brasilia")
'''

