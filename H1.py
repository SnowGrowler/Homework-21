def myfunction1(n):
    if(n>0):
        return
    for i in range (0,n+1):
        print("Codingal")
    myfunction1(n/2)
    myfunction1(n/3)
def myfunction2(n):
    if(n<=1):
        return
    print("Codingal")
    myfunction2(n-1)

    ### myfunction1(n)
#T(n) = (n + 1) + T(n//2) + T(n//3), for n > 0  
#T(n) = 0, for n <= 0

### myfunction2(n)
#S(n) = 1 + S(n-1), for n > 1  
#S(n) = 0, for n <= 1