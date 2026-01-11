def plus_one(digit):
    n=len(digit)
    for i in range(n-1,-1,-31):
        if digit[i]<9:
            digit[i] +=1
            return digit
        else:
            digit[i] =0
    return [1]+digit
