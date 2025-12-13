# from collections import Counter
# arr = list(map(int,input().split())) #5 5 5 6 6 6 6 6 7 7
# d = Counter(arr) # counter will change into dict
# Min = float("inf")
# Max = 0
# for freq in d.values():
#     if(freq>Max):
#         Max = freq
#     if(freq<Min):
#         Min = freq # 5:3,6:5,7:2
# print(Min+Max) # 5+2=7 

#majority element:-
# from collections import Counter
# class Solution:
#     def majorityElement(self, nums: List[int]) -> int:
#         n = len(nums)
#         half = n//2
#         d = Counter(nums)
#         for num,freq in d.items():
#             if(freq>half):
#                 return num
#majority element 2:-

# from collections import Counter
# class Solution:
#     def majorityElement(self, nums: List[int]) -> List[int]:
#         n = len(nums)
#         x = n//3
#         d = Counter(nums)
#         result = []
#         for num,freq in d.items():
#             if(freq>n//3):
#                 result.append(num)
#         return 

# matrix creation :-
# row = int(input())
# col = int(input())
# mat = []
# for _ in range(0,row):
#     lst = list(map(int,input().split()))
#     mat.append(lst)
# print(mat)
# 3  row output
# 4 col 
# 1 2 3 4 matrix
# 5 6 7 8 
# 9 10 11 12  

# iteration in matrix or travel in matrix
# mat = [[1,2,3,4],[5,6,7,8]]
# n = len(mat)
# m = len(mat[0])
# for row in range(0,n):
#     for col in range(0,m):
#         print(mat[row][col]) #output 1 2 3 4 5 6 7 8 in vertical line
#diagonal matrix
# n = int(input()) 
# m = int(input())
# mat = []
# for i in range(0,n):
#     lst  = list(map(int,input().split())) # list input   
#     mat.append(lst)
# for row in range(0,n):                
#     for col in range(0,m):
#         if(row == col):
#          print(mat[row][col],end=" ")

# another side
# n = int(input()) 
# m = int(input())
# mat = []
# for i in range(0,n):
#     lst  = list(map(int,input().split())) # list input   
#     mat.append(lst)
# for row in range(0,n):    
#     print(mat[row][row])
#secondary diagonal 
# n = int(input()) 
# m = int(input())
# mat = []
# for i in range(0,n):
#     lst  = list(map(int,input().split())) # list input   
#     mat.append(lst)
# for row in range(0,n):
#     print(mat[row][n-1-row],end=" ")  
#  