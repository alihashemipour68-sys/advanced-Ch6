class Point:
    def __init__(self,x,y):
        self.x=x
        self.y=y

    def __getitem__(self,index):
        if index==0:
            return self.x
        elif index==1:
            return self.y
        
    def __eq__(self,other):
        if (self.x==other.x) and (self.y==other.y):
            return True
        else:
            return False

    def __str__(self):
        return f"{self.__class__.__name__}({self.x}, {self.y})"


p1=Point(12,5)
print(f"x: {p1.x}")
print(f"y: {p1.y}")
print(p1[0])
print(p1[1])