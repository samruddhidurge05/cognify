#Task: Fibonacci Sequence

def fibonacci(n):
    if n==0:
        return 0
    elif n==1:
        return 1
    else:
        return fibonacci(n-1)+fibonacci(n-2)




num=int(input("Enter a number to to generate a fibonacci series: "))

for i in range(num):
    
    fibo=fibonacci(i)
    print(fibo)

    