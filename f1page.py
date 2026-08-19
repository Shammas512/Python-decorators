def my_decorator(original_function , hello):
    
    
    def wrapper(*args, **kwargs):
        print("Good Morning")
        print(args)
        original_function(*args)
        print("Thanks for using this function")
        
    return wrapper

# 2. Function ke upar direct @my_decorator lagao
@my_decorator
def add(a, b):
    print(a + b)  
add(1,2)          
@my_decorator
def subtract(a,b):
    print(a - b)
subtract(3,1)