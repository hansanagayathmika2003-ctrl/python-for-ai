
# age = 25
# has_license = True

# can_drive = age >= 16 and has_license 
# print(can_drive)



# name = "Hansana"

# string = f"Hi there, my name is {name}"

name = "Hansana"

name.lower()
name.upper()

sentence = "my name is hansana"

sentence.title()

message= "I love Python programming with Python "

print("Python" in message)
print(message.startswith("I"))
print(message.endswith("Python "))


temperature = 38

if temperature > 30:
    print("It's very Hot!")
elif temperature > 25:
    print("It's Hot")
else: 
    print("It's nice weather!")    


score = 80

if score >= 90:
    print("A -Excellent")
elif score >= 80:
    print("B - Good job")
elif score >= 70:
    print("C - Keep it up") 
else:
    print("F")    


has_ticket = False
age = 13

if has_ticket:
    if age >= 18:
        print("Enjoy the movie")
    else:
        print("Need supervision")    
else: 
    print("Please buy a ticket")  



for i in range(5):
    print("Hello world!")

for i in range(1,6):
    print(i)    

for i in range (0,10,2):
    print(i)    



age = 25
has_license = False

my_list = ["Alice", 25, age, True, has_license]

name= my_list[0]
age = my_list[1]    