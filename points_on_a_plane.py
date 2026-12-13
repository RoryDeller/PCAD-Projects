import math


class Point:
    def __init__(self, x=0.0, y=0.0):
        self.__x = x
        self.__y = y

    def getx(self):
        return self.__x 
        
    def gety(self):                          # sqrt((x1-x2)**2 + (y1-y2)**2)
        return self.__y                       

    def distance_from_xy(self, x, y):   
        return math.sqrt((self.getx() - x) ** 2 + (self.gety() - y) ** 2)
        

    def distance_from_point(self, point):
       return math.sqrt((self.getx() - point.getx()) ** 2 + (self.gety() - point.gety()) ** 2)


point1 = Point(0, 0)
point2 = Point(1, 1)
print(point1.distance_from_point(point2))
print(point2.distance_from_xy(2, 0))



# Feedback:
# With reflection we are using objects to compute a hypotenuse with another object argument pair(s) of (x,y)
# hypot() covers sqrt(x**2 + y**2), so you only need x1 - x2, y1 -y2 as arguments to shorten the statement
# instead of repeating the formulae twice. We can invoke distance_from_xy with point2 attributes as the same args
# Any statement repeated can be eliminated if already stated in another function

#####################

# Sample solution

import math


class Point:
    def __init__(self, x=0.0, y=0.0):
        self.__x = x
        self.__y = y

    def getx(self):
        return self.__x

    def gety(self):
        return self.__y             # abs() optional for returning a non signed integer

    def distance_from_xy(self, x, y):          
        return math.hypot(abs(self.__x - x), abs(self.__y - y))

    def distance_from_point(self, point):
        return self.distance_from_xy(point.getx(), point.gety())


point1 = Point(0, 0)
point2 = Point(1, 1)
print(point1.distance_from_point(point2))
print(point2.distance_from_xy(2, 0))
    