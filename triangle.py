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


class Triangle:
    def __init__(self, vertice1, vertice2, vertice3):
        self.v1 = vertice1
        self.v2 = vertice2
        self.v3 = vertice3


    def perimeter(self):
       return (self.v1.distance_from_point(self.v2) + self.v2.distance_from_point(self.v3) + self.v3.distance_from_point(self.v1))
    

triangle = Triangle(Point(0, 0), Point(1, 0), Point(0, 1))
print(triangle.perimeter())



# Feedback: 
# The iterable is optional as triangles always have 3 sides so the list won't scale
# Less repeated statements in the return line for better readability by using an iterable as well

######################################

# Sample solution


class Triangle:
    def __init__(self, vertice1, vertice2, vertice3):
        self.__vertices = [vertice1, vertice2, vertice3]

    def perimeter(self):
        per = 0
        for i in range(3):
            per += self.__vertices[i].distance_from_point(self.__vertices[(i + 1) % 3])
        return per


triangle = Triangle(Point(0, 0), Point(1, 0), Point(0, 1))
print(triangle.perimeter())
    