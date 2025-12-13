#syntax  = [start:end:step]
# s = "sriveena"
# print(s[0:8:2])
 
# s = [10,1,8,7,5,98,3]
# print(s[3:6])  #[7, 5, 98]

# to reverse a string or list
#[::-1]
# s = [10,1,8,7,5,98,3]
# print(s[::-1])  #s = [10,1,8,7,5,98,3]

# to find largest odd number
#s = "1 2 4 6 8 9 5 3 8 1 2 4"

# largest odd number
# class Solution:
#     def largestOddNumber(self, num: str) -> str:
#         ind = -1
#         n = len(num)
#         for i in range(n-1,-1,-1): #traverse from back
#             if(int(num[i])%2==1): #find the odd number
#                 ind = i           #store the data
#                 break              #break the loop
#         return num[0:ind+1]        #applying slicing from the 0 to index+1

#palindrome
# class Solution:
#     def isPalindrome(self, x: int) -> bool:
#         x_str=str(x)
#         if x_str==x_str[::-1]:
#             return True
#         else:
#             return False

 #valid anagram
# class Solution:
#     def isAnagram(self, s: str, t: str) -> bool:
#         s_sort="".join(sorted(s)) # to sort a string in alphabetical order
#         t_sort="".join(sorted(t))  
#         if s_sort==t_sort:
#             return True
#         else:
#             return False
  
# another line 
#return sorted(s) == sorted(t)

# arr = list(map(int,input().split())) # 1 2 3 4 5
# print(min(arr))
# print(max(arr))
# print(sum(arr)) # 1 5 15 

# arr = list(map(int,input().split()))
# s = set()
# for i in arr:
#     s.add(i)
# s=sorted(s)
# lst = list(s)
# print(lst[-2])  #  another method arr=sorted(set(arr))
 
# 2nd largest no ( without using in bulit function)
# arr = list(map(int,input().split()))
# Max = arr[0]
# n = len(arr)
# for i in range(1,n):
#     if(arr[i]>Max):
#         Max = arr[i]
# print(Max)
 
#2nd max largest number
# arr = list(map(int,input().split()))
# Max = arr[0]
# n = len(arr)
# for i in range(1,n):
#      if(arr[i]>Max):
#          Max = arr[i]
#          sMax = float("-inf")
# for i in range(0,n) :
#     if(arr[i]>sMax and arr[i]!=Max) :
#           sMax = arr[i]     
# print(sMax)  

# collections 
#count used make a dictionary pair in a list
from collection import counter

