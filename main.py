def prints(n):
    if (n<=0):
        return
    print("Hello!")
    prints(n/2)
    prints(n/2)
    #T(n)=T(n/2)+T(n/2)+0(1)Whenn>0
    #T(n)=0(1)when<=0
    #The recurtion trees forT(n)=T(n/2)+0(1)will be