class myClass():
    def __init__(self, name):
        self._protected_variable = "This is a protected variable"

    def _protected_method(self):
        print("This is a protected method")


my_class = myClass()
print(my_class._protected_variable)

my_class._protected_method()