from math import hypot

class Vector2D:
    DIMENSION = 2
    def __init__(self,x,y):
        self._x,self._y=x,y
    @classmethod
    def from_points(cls,start,end):
        return cls(end[0]-start[0],end[1]-start[1])
    @property
    def x(self): return self._x
    @property
    def y(self): return self._y
    def _index(self,key):
        if isinstance(key,str):
            if key not in ('x','y'): raise KeyError(key)
            return ('x','y').index(key)
        if not isinstance(key,int): raise TypeError(key)
        if key not in (-2,-1,0,1): raise IndexError(key)
        return key%2
    def __getitem__(self,key): return (self.x,self.y)[self._index(key)]
    def __setitem__(self,key,value):
        if self._index(key)==0: self._x=value
        else: self._y=value
    def __repr__(self): return f'Vector2D({self.x!r}, {self.y!r})'
    def __add__(self,other):
        if not isinstance(other,Vector2D): return NotImplemented
        return Vector2D(self.x+other.x,self.y+other.y)
    def __mul__(self,scalar):
        if not isinstance(scalar,(int,float)): return NotImplemented
        return Vector2D(self.x*scalar,self.y*scalar)
    __rmul__=__mul__
    def __abs__(self): return hypot(self.x,self.y)
    def dot(self,other): return self.x*other.x+self.y*other.y
    def __matmul__(self,other):
        if not isinstance(other,Vector2D): return NotImplemented
        return self.dot(other)
