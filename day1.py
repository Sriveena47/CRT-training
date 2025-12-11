#variables 
'''
x= int(input())
print(type(x))
y = input()
print(type(y))
#conditional statements
marks=int(input())
if(marks>=90): 
    print("Dis")
elif(marks>=75):
    print("first")
elif(marks>=60):
    print("sec")
elif(marks>=27):
    print("pass")
else:
    print("fail")
#function are classified in 2 parts 
#function def 
#function call 
def siri(a,b):   #defining a function
    print(a+b)
a=10
b=20
siri(a,b)       #calling a function

def siri(a,b): 
    return b  
    print(a)
a=10
b=20
print(siri(a,b) )

#recursion
# def siri():
#     print(1)
#     siri()
# siri()

#1 2 3 4 5
def func(x):
    if (x==0):   #base condition
        return
    print(x)
    func(x-1)
x=5
func(x)

#5 4 3 2 1
def func(x):
    if (x==0):   #base condition
        return
    func(x-1)
    print(x)
x=5
func(x)  

#range(start,stop,skip)
for variable in range(1,13,3):    #1 4 7 10 
    print(variable)
for variable in range(8,0,-1):     # 8 7 6 5 4 3 2 1
    print(variable)
for variable in range(8,-1,-2):    # 8 6 4 2 
    print(variable)
'''

#patterns
# def print_traingle(n):
#     for i in range(n):
#         for j in range(n):
#             print("*",end=" ")
#         print()
# n=int(input())
# print_traingle(n)
# * * * * * 
# * * * * * 
# * * * * * 
# * * * * * 
# * * * * *
# n=5
# for i in range(n):
#     for j in range(i):
#         print("*",end=" ")
#     print()


# * 
# * *
# * * *
# * * * *

# n=5
# for i in range(1,n+1):
#     for j in range(n-i):
#         print(" ",end=" ")
#     for j in range(2*i-1):
#         print("*",end=" ")
#     print()
#         * 
#       * * * 
#     * * * * *
#   * * * * * * *
# * * * * * * * * *

    
# n=5
# for i in range(n):
#     for j in range(n-1-i):
#         print(" ",end=" ")
#     for j in range(i+1):   
#         print("*",end=" ")
#     print()

#         *
#       * *
#     * * *
#   * * * *
# * * * * *


# n=5
# for i in range(n,0,-1):
#     for j in range(i):
#         print("*",end=" ")
#     print()
# * * * * * 
# * * * * 
# * * *
# * *
# *


# def print_traingle(n):
#     for i in range(n):
#         for j in range(1,i):
#             print(j,end=" ")
#         print()
# n=int(input())
# print_traingle(n)
# 1
# 1 2
# 1 2 3


# def print_traingle(n):
#     for i in range(n):
#         for j in range(i):
#             print(i,end=" ")
#         print()
# n=int(input())
# print_traingle(n)
# # 1 
# 2 2 
# 3 3 3 
# 4 4 4 4 
