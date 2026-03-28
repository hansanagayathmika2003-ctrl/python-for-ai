# import requests

# # Download a web page
# response = requests.get("https://api.github.com")
# print(response.status_code)  # Should print 200


# 5+3

# total = 50+60


# string = "My name is Hansana"

# long_string = """
#  Hansana Gayathmika 
#  Hello!
# """
# print(long_string)

# first_name = "Hansana"
# last_name = "Gaythmika"

# full_name = first_name + " " + last_name

# long_dash = "-" * 10

# len(long_dash)

# is_logged_in = True\

# age = 14

# can_vote = age >= 18





# age = 25
# has_license = True

# can_drive = age >= 16 and has_license 
# print(can_drive)







# try:
#     result = 50 /0
# except:
#     print("Hansana")



# class Dog:
#     def __init__(self, name, breed):
#         self.name = name
#         self.breed = breed

# class cat:
#     def __init__(self, name, color):
#         self.name= name
#         self.color = color

# dog1 = Dog("kiki", "wal balla")
# dog2 = Dog(name="kalu", breed="rotwiler")

# dog1.breed
# dog2.name




# class APIConfig:
#     def __init__(self, api_key, model="gpt-3.5-turbo", max_tokens=100):
#         self.api_key = api_key
#         self.model = model
#         self.max_tokens = max_tokens
#         self.base_url = "https://api.openai.com/v1"

# # Create different configurations
# # Using positional for required arg, named for optional
# dev_config = APIConfig("sk-dev-key", max_tokens=50)

# # Using all named arguments (clearest)
# prod_config = APIConfig(api_key="sk-prod-key", model="gpt-4", max_tokens=1000)

# # Access the configuration
# print(dev_config.model)        # gpt-3.5-turbo
# print(prod_config.model)       # gpt-4
# print(prod_config.max_tokens)  # 1000





# class DataValidator:
#     def __init__(self):
#         self.errors = []
    
#     def validate_email(self, email):
#         if "@" not in email:
#             self.errors.append(f"Invalid email: {email}")
#             return False
#         return True
    
#     def validate_age(self, age):
#         if age < 0 or age > 150:
#             self.errors.append(f"Invalid age: {age}")
#             return False
#         return True
    
#     def get_errors(self):
#         return self.errors

# # Use the validator
# validator = DataValidator()

# # Notice: we don't pass self, just the email
# validator.validate_email(email="bad-email")
# validator.validate_age(age=200)

# # Or using positional arguments
# validator.validate_email("another-bad-email")
# validator.validate_age(150)

# print(validator.get_errors())
# # ['Invalid email: bad-email', 'Invalid age: 200', 'Invalid email: another-bad-email']







# class Dog:
#     def __init__(self, name):
#         self.name = name

#     def bark(self):
#         print("Bark!!!")


# dog1 = Dog(name="kiki")

# dog1.name
# dog1.bark()
        





# # Parent class - general animal
# class Animal:
#     def __init__(self, name):
#         self.name = name
    
#     def eat(self):
#         return f"{self.name} is eating"
    
#     def sleep(self):
#         return f"{self.name} is sleeping"

# # Child class - specific animal
# class Dog(Animal):
#     def bark(self):
#         return f"{self.name} says woof!"

# # Create a dog - using positional argument
# my_dog = Dog("Buddy")
# # Or with named argument
# my_dog2 = Dog(name="Max")

# # Dog can do animal things (inherited)
# print(my_dog.eat())    # Buddy is eating
# print(my_dog2.sleep())  # Buddy is sleeping

# # Dog can also do dog things
# print(my_dog2.bark())   # Buddy says woof!




# class Animal:
#     def __init__(self, name):
#         self.name = name
#         self.is_pet = True

# class Dog(Animal):
#     def __init__(self, name, breed):
#         super().__init__(name)  # Pass name to parent's __init__
#         self.breed = breed      # Dog-specific attribute
    
#     def describe(self):
#         return f"{self.name} is a {self.breed}"

# # Create dogs with breeds - positional arguments
# golden = Dog("Buddy", "Golden Retriever")

# # Or with named arguments (clearer)
# poodle = Dog(name="Max", breed="Poodle")

# print(golden.describe())  # Buddy is a Golden Retriever
# print(golden.is_pet)      # True (inherited from Animal)




class Animal:
    def __init__(self, name):
        self.name = name
    
    def make_sound(self):
        return f"{self.name} makes a sound"

class Dog(Animal):
    def make_sound(self):  # Override parent method
        return f"{self.name} barks: Woof!"

class Cat(Animal):
    def make_sound(self):  # Override parent method
        return f"{self.name} meows: Meow!"

# Different animals, different sounds
generic = Animal(name="Something")
dog = Dog(name="Buddy")
cat = Cat(name="Whiskers")

print(generic.make_sound())  # Something makes a sound
print(dog.make_sound())      # Buddy barks: Woof!
print(cat.make_sound())      # Whiskers meows: Meow!