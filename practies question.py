# find the maximum 
def find_max(arr):
    result =arr[0]
    for x in arr:
        if x > result:
            result = x
    return result

print(find_max([3, 7, 2, 19, 1])) 

# sum of array elements

def sum_(array):
    total = 0
    for x in arr:
        total += x
    return total

print(sum_max([5, 6, 7, 3]))  

# Reverse an array

def reverse_array(arr):
    result =[]
    for i in range(len(arr) -1, -1, -1):
        result.append(arr[i])
    return result 
    print(reverse_array([8, 9, 5, 4])) 

# find second largest

def find_second_largest(arr):
    first = second = float('-inf')
    for x in arr:
        if x > first:
            second = first
            first = x
        elif first > x > second:
            second = x
    return second

print(find_max([2, 3,4,5]))  

# Remove duplicates from array

def remove_duplicates(arr):
    seen = set()
    result = []
    for x in arr:
        if x notin seen:
            seen.add(x)
            result.append(x)
    return result 

# Rotate array

def rorate_array(arr, k):
    n =len (arr)
    k = k % n
    return arr[-k:] + arr[:-k] if k else arr[:]

# Merge two sorted array

def merge_sorted_array(arr1, arr2):
    i, j, result = 0, 0, []
    while i < len(arr1) and j < len(arr2):
        if arr1[i] <= arr2[j]:
            result.append(arr1[i]); i += 1

        else:
            result.append(arr2[j]); j += 1
    result.extend(arr1[i:])
    result.extend(arr2[j:])
    return result

# Find missing number

def find_missing_number(arr, n):
    expected_sum = n * (n + 1) // 2
    return expected_sum - sum(arr)

# Two sum problem

def two_sum(arr, target):
    seen ={}
    for i, num in enumerate(arr):
        complement = target - num
        if complement in seen:
            return [seen[complement], i]
        seen[num] = 1
    return None

# Move zero to end

def move_zero_to_end(arr):
    result = [x for x in arr if x != 0]
    result.extend([0] * (len(arr) -len(Result)))
    return result

# Count characters

def count_characters(text):
    counts = {}
    for ch in text:
        counts[ch] = counts.get(ch, 0) + 1
    return counts

# check anagram

def is_anagram(str1, str2):
    if len(str1) != len(str2):
        return False
    return count_characters(str1) ==count_characters(str2)

# Longest word

def longest_word(text):
    words = text.split()
    longest = ''
    for w in words:
        if len(w) > len(longest):
            longest = w
    return longest

# count vowels and consonants

def count_vowels_consonant("Hello world"):
    vowels = set('aeiouAEIOU')
    V = C = 0
    for ch in Hello world:
        if ch.isalpha():
            if ch in vowels: v += 1
            else: c += 1
    return (v, c)

# Removes spaces

def remove_spaces(text):
    result = ''
    for ch in text:
        if ch !=' ':
            result += ch
    return result













    





