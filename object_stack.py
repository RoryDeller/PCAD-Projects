class Stack:                                # Define the class  

    def __init__(self):                     # Define the constructor (). 
            
        self.public_stack = [2,3]       # Put our stack in as a list property of the object
        self.__private_stack = []       # Underscores makes the class component private hence encapsulated
                                        # dots specify object properties, not to be confused only as methods

    def push(self, val):
        self.__private_stack.append(val) 

    def pop(self):
        val = self.__private_stack[-1]
        del self.__private_stack[-1]
        return val


# all methods must have the following chosen constructor parameter to pass the intended object
# an attribute error is given when trying to get encapsulated attributed from an object directly, so we must use a method
# whereas non private object attributes are still treated as public data while attributed to the object identifier

stack_object_1 = Stack()
print(stack_object_1.public_stack)

stack_object_2 = Stack()
stack_object_2.public_stack.append(4)
stack_object_2.push((4)-2)
print(stack_object_2.public_stack)

stack_object_3 = Stack()
stack_object_3.push(2)
stack_object_3.push(stack_object_2.pop() +1)
print(stack_object_3.pop())                 #take the top of stack 2, and then remove it in stack 3 shown in console


#------------------------------------------------------------------------------------------------------------------------------------------

class AddingStack(Stack):               # Make a subclass with by invoking the superclass constructor 
    def __init__(self):
        Stack.__init__(self)            # Now Addingstack has the same 2 stack lists attributes from Stack class
        self.__sum = 0                  # any other initialisation from the base constructor must invoke its parameter use the constructor method

    def push(self, val):                
        self.__sum += val
        Stack.push(self, val)
                                        # push() and pop() overrides Stack as a different functionality as part of AddingStack
    def pop(self):
        val = Stack.pop(self)
        self.__sum -= val
        return val

    def get_sum(self):                  # get and set methods are necessary methods for changing encapsulated attributes 
        return self.__sum

subclass_stack = AddingStack()

for i in range(5):
    subclass_stack.push(i)
print("The sum of the subclass stack is ",subclass_stack.get_sum())

for i in range(5):
    print(subclass_stack.pop())

print("The final stack amount is ", subclass_stack.get_sum())      
