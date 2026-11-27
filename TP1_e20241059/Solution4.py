# Part A
print('int("7") + 3.5          ->', int("7") + 3.5)           
print('str(10) * 3             ->', str(10) * 3)              
print('bool(""), bool(" ")     ->', (bool(""), bool(" ")))    
print('int(3.99)               ->', int(3.99))                
print('float("1e3")            ->', float("1e3"))             
print('int(True) + float("2.5")->', int(True) + float("2.5")) 
print('round(2.5), round(3.5)  ->', (round(2.5), round(3.5))) 
print('type(10 / 2)            ->', type(10 / 2))             

# Part B
def safe_int(text):
    cleaned = text.strip()
    if not cleaned:
        return None
    try:
        return int(float(cleaned))
    except ValueError:
        return None

for sample in ["42", " -8 ", "3.9", "abc", ""]:
    print(repr(sample), "->", safe_int(sample))

# Part C
a = safe_int(input("Enter first number: "))
b = safe_int(input("Enter second number: "))
if a is None or b is None:
    print("Invalid input: please enter valid numbers.")
else:
    print(f"Sum: {a} + {b} = {a + b}")