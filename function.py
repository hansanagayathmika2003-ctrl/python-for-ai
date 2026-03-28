def greet():
    print("Hello!")
    pass

greet()


def say_goodbye():
    print("Goodbye!")
    print("See you later!")

say_goodbye() 
say_goodbye()   

def check_weather():
    temperature = 14
    if temperature >= 25:
        print("It's hot!")
    else: 
        print("It's nice day!") 

check_weather()           

def greet_alice():
    print("Hello Alice")

def greet(name):
    print(f"Hello, {name}")

greet(name="Hansana")  


# def greet(first_name, last_name):
#     print(f"Hello, {first_name} {last_name}")


# greet(first_name="Hansana", last_name="Gayathmika")    

def greet(last_name = "Gaythmika" , first_name="Hansana"):
    print(f"Hello, {first_name} {last_name}")

greet(first_name="Danusha", last_name="Udana")







def calculate_total(price, tax_rate, discount):
    tax = price * tax_rate
    final_price = price + tax- discount
    print(f"Total: ${final_price}")

calculate_total(100, 0.08, 10)   






def create_profile(name, age, city):
    print(f"{name}, {age}, from {city}")


create_profile("Hansa",23, "Meegoda") 
create_profile(city="Colombo", age=25, name="malith")  


# def add_return(a,b):
#     return a+b

# result = add_return(a=10, b=20)

# result +5






def calculate_area(width, height):
    area = width * height
    return area

room_area = calculate_area(10, 12)
print(f"Room size: {room_area} sq feet")









def double(number):
    return number *2

result = double(5)

total = double(5) + double(3)

print(f"{total}")
print(double(10))

if double(7) > 10:
    print("Big number")


def simple_number():
    
    numbers = [1, 2, 3, 4, 5]
    first_nummber = numbers[0]
    last_numbers = numbers[-1]

    return first_nummber , last_numbers
    
    

