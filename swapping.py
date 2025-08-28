# using Temp
x=10
y=5
temp= x
x=y
y= temp
print("After swap:",x,y)

# without using Temp
x=10
y=5
x,y=y,x
print(x,y)

# using Arithmetic operation
x=10
y=5
x=x+y
y=x-y
x=x-y
print(x,y)