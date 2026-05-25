#1.Write a Python program to check if a number is even or odd.
n=int(input('enter a number: '))
if n%2==0:
    print('number is even')
else:
    print('the number is odd')

#2.Find the factorial of a number.
n = 5
fact = 1
for i in range(1, n + 1):
    fact *= i
print(fact)

#3.Reverse a string.
a='hello'
print(a[::-1])

#4. Check if a string is a palindrome
s = "madam"
if s == s[::-1]:
    print("Palindrome")
else:
    print("Not palindrome")

#5. Find the largest element in a list
l=[5,10,60,99,56]
print(max(l))

#6.Sum of all numbers in a list
l=[5,10,60,99,56]
print(sum(l))

#7. Count the number of vowels in a string
s = "hello world"
vowels = "aeiouAEIOU"
count = 0
for i in s:
    if i in vowels:
        count += 1
print(count)

#8. Remove duplicates from a list
numz = [1, 2, 2, 3, 4, 4]
unique = list(set(numz))
print(unique)

#9. Check if a number is prime
n = 7
is_prime = True
for i in range(2, int(n ** 0.5) + 1):
    if n % i == 0:
        is_prime = False
        break
print(is_prime)

#10. Fibonacci series up to n terms
n = 5
a, b = 0, 1
for _ in range(n):
    print(a, end=" ")
    a, b = b, a + b

#11. Find the second largest number in a list
nums = [5, 3, 8, 1, 8]
unique_nums = list(set(nums))
unique_nums.sort()
print(unique_nums[-2])

#12. Find common elements in two lists
a = [1, 2, 3]
b = [2, 3, 4]
common = list(set(a) & set(b))
print(common)

#13.Merge two dictionaries
d1 = {"a": 1, "b": 2}
d2 = {"c": 3, "d": 4}
d1.update(d2)
print(d1)

#14. Check if a list is empty
lst = []
if not lst:
    print("Empty")
else:
    print("Not empty")

#15. Find the frequency of elements in a list
nums = [1, 2, 2, 3, 3, 3]
unique_items = set(nums)
freq = {item: nums.count(item) for item in unique_items}
print(freq)

