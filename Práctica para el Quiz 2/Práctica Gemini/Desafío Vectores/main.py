class Vector2D:
    def __init__(self, x, y):
        self.x = x
        self.y = y
    
    def __str__(self):
        return f"Vector(x={self.x}, y={self.y})"
    
    def __add__(self, vector):
        sum_vector_x = self.x + vector.x
        sum_vector_y = self.y + vector.y
        return Vector2D(sum_vector_x, sum_vector_y)
    
    def __eq__(self, otro):
        return self.x == otro.x and self.y == otro.y
        

v1 = Vector2D(5,10)
v2 = Vector2D(2,3)

v3 = v1 + v2
print(v3)

v4 = v3 + v1
print(v4)

print(v4 == v1)
print(v2 == v2)
