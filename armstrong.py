n=int(input())
t=n
sum=0
while t>0:
    d=t%10
    sum=sum+d*d*d
    t=t//10
if sum==n:
    print("armstrong")
else:
    print("not armstrong")