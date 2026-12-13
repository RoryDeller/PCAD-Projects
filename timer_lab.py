class Timer:
    def __init__(self, hour = 0, minute = 0, second = 0):
        self.__time = [hour,minute,second]               

    def __str__(self):                               # without __str__() an object can only print its memory address 
        temp = []                                  
        for i in range(0,3,1):
            value = self.__time[i]
            if value < 10:
                temp.append(f"0{value}")
            else: temp.append(value)
        return f"{temp[0]}:{temp[1]}:{temp[2]}"


    def next_second(self):                           # When the time hits midnight, we break the increment at 00:00:00
        overlap = 0                                  # Overlap count second + minute limits before evaluating hour limits
        for i in range(2,-1,-1):
            if overlap < 2 and self.__time[i] >=59:
                self.__time[i] = 0
                overlap += 1
                self.__time[i-1] += 1
            elif self.__time[i] >= 23:
                self.__time[0] = 0
                break
        if overlap == 0:   self.__time[2] += 1
                

            
    def prev_second(self):                        
        self.__time[2] -= 1
        for i in range(2,-1,-1):
            if self.__time[i] < 0 and i > 0:
                self.__time[i] = 59
                if i > 0:
                    self.__time[i-1] -= 1
        if self.__time[0] < 0:
            self.__time[0] = 23

            
           


timer = Timer(23, 59, 59)
print(timer)
timer.next_second()
print(timer)
timer.prev_second()
print(timer)



# Feedback:
# Ensuring a 3 layer cascade is implemented to carry the 1 from both directions while still keeping the same complexity with list iterables
# try not to increase complexity if not specified in the lab, otherwise more bugs are introduced despite having a passed the outputs
# or perhaps I am fine spending longer on labs if I do it intentionally, but at the moment its out of habit


#######################################################################

# Sample Solution:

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


    