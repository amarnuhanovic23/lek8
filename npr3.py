class myClass():
    def __init__(self, name):
        self.__private_variable = "This is a private variable"

    def __private_method(self):
        print("This is a private method")


my_class = myClass()
print(my_class.__private_variable)

my_class.__private_method()