import matplotlib.pyplot as plt
def sum_l(n):
    sum=0
    steps=0
    for i in range(1,n+1):
        sum+=i
        steps+=1
    return sum,steps

def sum_e(n):
    sum = 0
    steps=1
    sum=(n*(n+1))/2
    return sum,steps

def sum_r(n):
    if n == 0:
        return 0        
    return n + sum_r(n-1)

n=int(input("Enter a Number: "))
print("Sum using Loop:",sum_l(n))
print("Sum using Equation:",sum_e(n))
print("Sum using Recursion:",sum_r(n))
num_value=[int(i) for i in range(1,n+1)]
plt.plot(num_value,[sum_l(i) for i in range(1,n+1)],label="Loop")
plt.plot(num_value,[sum_e(i) for i in range(1,n+1)],label="Equation")
plt.plot(num_value,[sum_r(i) for i in range(1,n+1)],label="Recursion")
plt.xlabel("N values")
plt.ylabel("Steps")
plt.title("Comparison of Sum Methods")
plt.legend()
plt.show()