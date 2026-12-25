import sympy as sp

x , y = sp.symbols('x y')

f= x*x + y + x

dx = sp.diff(f, x)
dy = sp.diff(f,y)

print(dx, dy)