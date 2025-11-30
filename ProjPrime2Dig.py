
print("Written below are all the 2 digit prime numbers :-")

prime=[True for i in range(100)]

p=2

while p*p<=100:
    if prime[p]==True:
        for i in range(p*p,100,p):
            prime[i]=False
    p=p+1

for a in range(10,100):
    if prime[a]==True:
        print(a)


