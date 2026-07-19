# # import math

# # def factorial(n):
# #     if n < 0:
# #         raise ValueError("Factorial not defined for negative numbers")
# #     return math.factorial(n)

# # Example usage
# #print(factorial(5))  # Output: 120

# # def factorial(n):
# #     if n <= 1:
# #         return 1
# #     return n * factorial(n - 1)
# # fact = factorial(4)
# # print(f"Factorial of 5 is: {fact}")  # Output: Factorial

# nums = [4, 6, 2, 8]

# def Addition(numbers):
#     if not numbers:
#         return 0
#     return numbers[0] + Addition(numbers[1:])

# result = Addition(nums)
# print(f"The sum is: {result}") 

# def search(numbers, target):

#     if not numbers:
#         return False
    
#     if numbers[0] == target:
#         return True
    
#     return search(numbers[1:], target)

#     for i, x in enumerate(nums):
#         if x == target:
#             return i 
#         return -1   
        

# print(search(nums, 6))  
# print(search(nums, 5))   
#     for num in nums:
#         total+=num
#     return total

# result = addition(nums)
# print(f"Sum of {nums} is: {result}")  # Output: Sum of [4, 6, 2, 8] is: 20


def vb(num):
    if len(num) == 1:
        return num[0]
    vb = vb(num[1:])
    if num[0] > vb:
        return num[0]
    else:
        return vb
print(vb([12,5,30,8]))  # Output: 8