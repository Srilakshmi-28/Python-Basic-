#FIND LARGEST NUMBER IN A LIST
def find_largest(nums):
    if not nums:            
        return None
    
    max_val = nums[0]

    for num in nums:
        if num > max_val:
            max_val = num
    
    return max_val
numbers = ([10, 5, 20, 8])
result = find_largest(numbers)
print(result)

# COUNT EVEN NUMBERS IN A LIST
def count_even(nums):
    if not nums:          
        return 0

    count = 0

    for num in nums:
        if num % 2 == 0:
            count += 1
    
    return count
numbers = ([2, 7, 8, 10])
result = count_even(numbers)
print(result)

#REVERSE A STRING (WITHOUT slicing)
def reverse_string(text):
    chars = []

    for i in range(len(text) - 1, -1, -1):
        chars.append(text[i])

    return "".join(chars)
string = ("hello")
reversed_string = reverse_string(string)
print(reversed_string)

#CHECK IF STRING IS PALINDROME
def is_palindrome(s):
    left = 0
    right = len(s) - 1

    while left < right:
        if s[left] != s[right]:
            return False
        left += 1
        right -= 1

    return True
print(is_palindrome("level"))

#LINEAR SEARCH
def linear_search(nums, target):
    for i in range(len(nums)):
        if nums[i] == target:
            return i
    return -1
nums = [4, 9, 2, 7]
target = 2
result = linear_search(nums, target)
print(result)  

#SECOND LARGEST ELEMENT
def second_largest(nums):
    if len(nums) < 2:
        return None

    largest = float('-inf')
    second = float('-inf')

    for num in nums:
        if num > largest:
            second = largest
            largest = num
        elif num > second and num != largest:
            second = num
    return second
print(second_largest([10, 40, 30, 20])) 

#COUNT FREQUENCY OF ELEMENTS IN A LIST
def count_frequency(nums):
    freq = {}
    for num in nums:
        freq[num] = freq.get(num, 0) + 1
    return freq

#MERGE TWO SORTED LISTS
def merge_sorted_lists(A, B):
    i = j = 0
    merged = []
    while i < len(A) and j < len(B):
        if A[i] < B[j]:
            merged.append(A[i])
            i += 1
        else:
            merged.append(B[j])
            j += 1
    while i < len(A):
        merged.append(A[i])
        i += 1
    while j < len(B):
        merged.append(B[j])
        j += 1
    return merged
print(merge_sorted_lists([1, 3, 5], [2, 4, 6]))

#Find Second Largest number in the list Without Sorting
def second_largest(nums):
    if len(nums) < 2:
        return None   
    largest = float('-inf')
    second = float('-inf')
    for num in nums:
        if num > largest:
            second = largest
            largest = num
        elif num > second and num != largest:
            second = num
    if second == float('-inf'):
        return None   
    return second
print(second_largest([10, 40, 30, 20]))   

#list of tuples find the product of all values
def column_product(data, k):
    product = 1
    for row in data:
        product *= row[k]
    return product
data = [(1, 2, 3), (4, 5, 6), (7, 8, 9)]
k = 1
result = column_product(data, k)
print("Product of values in column", k, ":", result)



