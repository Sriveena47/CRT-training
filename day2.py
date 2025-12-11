#day 2
#  rev pyramid
# n = int(input())
# for i in range(0,n):
#     for j in range(i):
#         print(" ",end=" ")
#     for j in range(2*n-2*i-1):
#         print("*",end=" ")
#     print()        

# * * * * * * * 
#   * * * * *
#     * * *
#       *

#half diamond star pattern n=5 
# n =int(input())  #5 1st part
# for i in range(n):
#     for j in range(i):
#         print("*",end=" ")
#     print()    
# for i in range(n,0,-1): #4 
#     for j in range(i):
#         print("*",end=" ")  
#     print()    
# *
# * *
# * * *
# * * * *
# * * * * *
# * * * *
# * * *
# * *
# *

#binary number triangle pattern n=5 
# n= int(input())
# for i in range(0,n):
#     for j in range(i+1):
#         if((i+j)%2==0):  if % of a no with 2 is zero then it is even no 
#             print(1,end=" ")
#         else:
#             print(0,end=" ") 
#     print()           
# 1 
# 0 1
# 1 0 1
# 0 1 0 1
# 1 0 1 0 1 
 
#fibonacci series
# def fibo(n):
#     if(n<=1):
#         return n 
#     a = fibo(n-1) 
#     b = fibo(n-2)
#     return a+b # another line return fibo(n-1)+fibo(n-2)
# n = int(input())
# print(fibo(n)) 


#rev a no by using while loop
# n = int(input()) # input 1234
# rev = 0
# while(n>0):
#     rem = n%10
#     rev = (rev)*10 +rem
#     n = n//10
# print(rev)  #output 4321

# class Solution:
#     def countPrimes(self, n: int) -> int:
#         def isprime(num):
#             c = 0
#             for i in range(1,num+1):
#                 if(num%i == 0):
#                     c+=1
#             if(c == 2):
#                 return True
#             else:
#                 return False
#         count = 0
#         for num in range(2,n):
#             if(isprime(num) == True):
#                 count+=1
#         return count   
        
#  list methods       
# print(dir(list))        


