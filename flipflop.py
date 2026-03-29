def flipflop(x):
    e=len(x)-1
    s=0
    while(s < e):
        if x[s]!=x[e]:
            return False
        s+=e
        e-=1
    return True
x=(1,2,3,4,11)
if flipflop(x):
    print("The tuple is a flipflop")
else:
    print("The tuple is not a flipflop")