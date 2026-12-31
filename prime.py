n=int(input())
prime=1
for i in range(2,n):
    if n%i==0:
        prime=0
if prime==1:
    print("true")
else:
    print("false")