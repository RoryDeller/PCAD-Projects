class WeekDayError(Exception):
    pass
	

class Weeker:
    week = ("Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun",)

    def __init__(self, day):
        if day not in self.week:            # self.week falls back to week class var or Weeker.week points it directly
            raise WeekDayError
        else:
            self.__day = day
        

    def __str__(self):
        return self.__day

    def add_days(self, n):
       new_day = n % 7                      # find the remainder of the week ignoring the beginning index past 0 
       self.__day = Weeker.week[new_day]

    def subtract_days(self, n):             # multiply by -1 to count back the remainder of the week starting backwards
        new_day = (n % 7 * -1) + 1          # add 1 forward at the end to ignore the index starting at 0
        self.__day = Weeker.week[new_day]


try:
    weekday = Weeker('Mon')
    print(weekday)
    weekday.add_days(15)
    print(weekday)
    weekday.subtract_days(23)
    print(weekday)
    weekday = Weeker('Monday')
except WeekDayError:
    print("Sorry, I can't serve your request.")



# Feedback: 
# - all obj properties include class vars too, hence when the lab wants all obj properties private include class vars
# - simplify (n % 7 * -1) + 1    to     (n % -7) + 1
# - sample solution allows all set methods to find the index first and then output the index at __str__. Saves a couple lines of code


######################################

# Sample solution


class WeekDayError(Exception):
    pass


class Weeker:
    __names = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun']

    def __init__(self, day):
        try:
            self.__current = Weeker.__names.index(day)
        except ValueError:
            raise WeekDayError

    def __str__(self):
        return Weeker.__names[self.__current]

    def add_days(self, n):
        self.__current = (self.__current + n) % 7           # 0 + 15 % 7 is still 1

    def subtract_days(self, n):
        self.__current = (self.__current - n) % 7           # 0 - 23 % 7 is still -2


try:
    weekday = Weeker('Mon')
    print(weekday)
    weekday.add_days(15)
    print(weekday)
    weekday.subtract_days(23)
    print(weekday)
    weekday = Weeker('Monday')
except WeekDayError:
    print("Sorry, I can't serve your request.")
    