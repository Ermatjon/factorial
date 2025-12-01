while True:
    b=input("stop?").lower()
    if b in "endexitstopquitbreak":
        break
    else:
        a= int(input("qaysi sonni faktoriali kerak: "))
        b=1
        for i in range(1,a+1):
           b*=i
        print(f"{a} sonning faktoriali {b}ga teng")
