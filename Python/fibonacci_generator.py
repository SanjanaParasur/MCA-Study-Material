def fibonacci():
    a,b=0,1
    while True:
        yield a
        a,b=b,a+b

#get first 10 fibonnaci number
gen=fibonacci()

for _ in range(10):
    print(next(gen))