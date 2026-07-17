def valid_triangle(sides):
     a, b, c = sides
     return (
        a > 0 and 
        b > 0 and 
        c > 0 and 
        a + b >=c and 
        b + c >=a and
        c + a >=b
    )

def equilateral(sides):
    if not valid_triangle(sides):
         return False
    return (
        sides[0] == sides[1] == sides[2]
    )

def isosceles(sides):
    if not valid_triangle(sides):
         return False
    return (
        sides[0] == sides[1] or
        sides[0] == sides[2] or
        sides[1] == sides[2]
    )



def scalene(sides):
    if not valid_triangle(sides):
         return False
    return (
        sides[0] != sides[1] and
        sides[0] != sides[2] and
        sides[1] != sides[2]
    )

