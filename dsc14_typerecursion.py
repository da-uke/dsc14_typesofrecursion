def heads(x,y):
    if x>y:
        return
    tails(x+1,y)
    print(x)
def tails(x,y):
    if x>y:
        return
    print(x)
    heads(x+1,y)

y=int(input("Enter a number"))
#tails(1,y)
def incdec(x):
    if x<1:
        return
    print(x)
    incdec(x-1)
    print(x)
incdec(y)
def fib(x):
    if x<=1:
        return x
    return fib(x-1)+fib(x-2)
def prtfib(y):
    for i in range(y):
        print(fib(i),end=" ")
a=int(input("Enter number"))
prtfib(a)