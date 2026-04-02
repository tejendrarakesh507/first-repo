# a=1
# b=2
# print(a+b)
# print(a-b)
# print(a*b)
# print(a/b)
# print(a%b)
# print(a**b)
# print(a//b)

# n=7
# if(n==1):
#     pass
# else:
#     for i in range(2,n):
#         if(n%i==0):
#             print("Not prime")
#             break
#     else:
#         print("Prime")
# n=3
# i=1
# fact=1
# while(i<=n):
#     fact=fact*i
#     i+=1
#     print(fact)
# fact=1
# n=int(input("Enter a number: "))
# for i in range(1,n+1):
#     fact=fact*i
#     print(fact)
                                            #important for exam program to print sum of number
sum=0
n=125
rem=0
while(n!=0):
    rem=n%10
    sum=sum+rem
    n=n//10
print(sum)

rev=0
n=125
rem=0
while(n!=0):
    rem=n%10
    rev=rev*10+rem
    n=n//10
print(rev)


