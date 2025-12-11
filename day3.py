# day3 
# n = int(input()) #n=36
# for i in range(1,n+1):
#     if(n%i==0):
#         print(i,end=" ")  
#output=1 2 3 4 6 9 12 18 36

#optimal approach for factors 
# n =int(input()) #n= 36
# for i in range(1,int(n**0.5)+1):
#     if(n%i==0):
#         print(i,end=" ")
#         if(i!=n//i): 
#             print(n//i,end=" ") #1 36 2 18 3 12 4 9 6 

#sieve method to count primes no
# class Solution:
#     def countPrimes(self, n: int) -> int:
#         prime = [1]*n
#         for ind in range(2,int(n**0.5)+1):
#             if(prime[ind] == 1):
#                 for j in range(ind*ind,n,ind):
#                     prime[j] = 0
#         c = 0
#         for i in range(2,n):
#             if(prime[i] == 1):
#                 c+=1
#         return c  

# n = int(input())
# prime = [1]*n # n= 30
# for ind in range(2,int(n**0.5)+1):
#             if(prime[ind] == 1):
#                 for j in range(ind*ind,n,ind):
#                     prime[j] = 0
# c = 0
# for i in range(2,n):
#     if(prime[i] == 1):
#         c+=1
# print(c)   

#swaping of two numbers
# a = 10
# b = 27
# a,b = b,a
# print(a,b) #output 27 10
 
# lst = [1,2,3,4]
# for i in lst:
#     print(i)

# lst = list(map(int,input().split()))
# even = 0
# odd = 0
# for i in lst:
#     if i%2==0:
#         even+=1
#     else:
#         odd+=1
# print(even)
# print(odd)
    
# lst = list(map(int,input().split())) # 1 2 3 4 5 6 
# odd = []
# even = []
# for i in lst:
#     if i%2 == 0:
#         even.append(i)
#     else:
#         odd.append(i)
# print(even) 
# print(odd)
# [2, 4, 6] output
# [1, 3, 5]

#removing even or odd number in the list
# lst = list(map(int,input().split()))
# for i in lst:
#     if i%2 == 0:# even cond
#         lst.remove(i)
# print(lst) # output [1, 3, 5, 7]

#clear cond
# lst = list(map(int,input().split()))
# lst.clear()
# print(lst)

#reverse an array 
# arr= [1 2 3 4 5] output =[5 4 3 2 1]
# lst = list(map(int,input().split()))
# lst.reverse()
# print(lst)

#rev method
# arr = list(map(int,input().split()))
# n = len(arr)
# half = n//2
# for ind in range(half):
#     arr[ind],arr[n-ind-1] = arr[n-ind-1],arr[ind]
# print(arr)

#remove a particular no 
# arr=[1,2,3,4,5]
# arr.remove(3)
# print(arr)
#[1, 2, 4, 5]

# empty set
# s = set()
# print(s) #  output :set()
