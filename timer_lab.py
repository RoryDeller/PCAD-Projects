class Timer:
    def __init__(self, hour = 0, minute = 0, second = 0):
        self.__time = [hour,minute,second]               

    def __str__(self):                               # without __str__() an object can only print its memory address 
        format = []                                  
        for i in range(0,3,1):
            value = self.__time[i]
            if value < 10:
                format.append(f"0{value}")
            else: format.append(value)
        return f"{format[0]}:{format[1]}:{format[2]}"


    def next_second(self):                           # When the time hits midnight, we break the increment at 00:00:00
        overlap = 0                                  # Ovelap/Underflow count second + minute limits before evaluating hour limits
        for i in range(2,-1,-1):
            if overlap < 2 and self.__time[i] == 59:
                self.__time[i] = 0
                overlap += 1
            elif self.__time[i] == 23:
                self.__time[0] = 0
                break
        else: self.__time[2] += 1

            
    def prev_second(self):                          
        underflow = 0
        for i in range(2,-1,-1):
            if underflow < 2 and self.__time[i] <= 0:
                self.__time[i] = 59  
                underflow += 1
            elif self.__time[i] <= 0:
                self.__time[i] = 23
                break 
        else: self.__time[2] -= 1
           


timer = Timer(10, 10, 59)
print(timer)
timer.next_second()
print(timer)
timer.prev_second()
print(timer)

timer2 = Timer(22,40,11)
timer2.prev_second()
print(timer2)

# Feedback:
# Output follows correct but I did not seperate the formatting from __str__ to a seperate a function explained in the lab hint
# Will not assume from now on all the template is minimum to fill in IF explicitely mentioning extra functions/methods

# Bugs:
# - format is a built in python function hence bad variable naming practice
# - if timer object has __.time = [10, 10, 59] the program fails to output "10:11:00" and gives instead "10:10:01" for no partial overlap

#######################################################################

# Solution:

def two_digits(val):
    s = str(val)
    if len(s) == 1:
        s = '0' + s
    return s


class Timer:
    def __init__(self, hours=0, minutes=0, seconds=0):
        self.__hours = hours
        self.__minutes = minutes
        self.__seconds = seconds

    def __str__(self):
        return two_digits(self.__hours) + ":" + \
               two_digits(self.__minutes) + ":" + \
               two_digits(self.__seconds)

    def next_second(self):
        self.__seconds += 1
        if self.__seconds > 59:
            self.__seconds = 0
            self.__minutes += 1
            if self.__minutes > 59:
                self.__minutes = 0
                self.__hours += 1
                if self.__hours > 23:
                    self.__hours = 0

    def prev_second(self):
        self.__seconds -= 1
        if self.__seconds < 0:
            self.__seconds = 59
            self.__minutes -= 1
            if self.__minutes < 0:
                self.__minutes = 59
                self.__hours -= 1
                if self.__hours < 0:
                    self.__hours = 23


    