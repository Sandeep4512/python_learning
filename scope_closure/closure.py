# scope : in Python, scope refers to the region of a program where a defined variable can have its existence and beyond that variable cannot be accessed. Python has two types of scopes: local and global.

# closure : A closure is a function object that has access to variables in its lexical scope, even when the function is called outside that scope. In Python, closures are created by defining a nested function (inner function) inside an outer function and returning the inner function.




def outer():
    message = "Hello Python"

    def inner():
        print(message)

    return inner  # function object is returned, not called



my_func = outer()  # my_func now holds the inner function
my_func()  # Calling the inner function, which prints "Hello Python"
