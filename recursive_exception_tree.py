
def print_exception_tree(thisclass, nest = 0):
    if nest > 1:
        print("   |" * (nest - 1), end="")
    if nest > 0:
        print("   +---", end="")

    print(thisclass.__name__)

    for subclass in thisclass.__subclasses__():
        print_exception_tree(subclass, nest + 1)


print_exception_tree(BaseException)

# Recursion is a good way to make recursive data structures
# This tree is a good use case to decide when to subclass a custom exception derived of its predefined state(s)
# This means exception handling can be "branched" without interferring with the general raised exceptions of the program
# Otherwise when missing on OOP ideas, data can be volatile to unintended behaviour when overemploying generic exceptions
# As a reward, you can invent your own rules of legal arithmetic when running python like this
# Remember to make sure your order of exception handling is followed by order of inheritence
    