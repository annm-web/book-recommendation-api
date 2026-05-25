numbers = [1, 2, 3, 4, 5, 6, 7, 8]
evens = list(filter(lambda x: x % 2 == 0, numbers))
print(evens)  # Output: [2, 4, 6, 8]



l=[1,2,3,4,5,6,7,8]
lst=list(map(lambda x: x**2, l))
print(lst)



_h=('hello')
print(_h)

h='hello'
print(h[::-1])

j='madam'
z = (j[::-1])
if j==z:
    print('palindrome')
else:
    print('not palindrome')


l=[1,2,3,4,5,6,7,8]
print(max(l))



m=[1,1,1,2,2,3,3,3,3,4,5,5]
for i in set(m):
    count = m.count(i)
    print(f'{i} appears {count} times')


fruits=['apple','banana','orange','mango','apple']
for i in set(fruits):
    count = fruits.count(i)
    print(f'{i} appears {count} times')



num = int(input('Enter a number: '))

if num > 1:
    for i in range(2, num):
        if num % i == 0:
            print('not prime')
            break
    else:
        print('prime')
else:
    print('not prime')




y=int(input('Enter a number: '))
if (y%4==0 and y%100!=0 or y%400==0):
    print('leap year')
else:
    print('not leap year')


choice=int(input('Enter your choice 1/2/3/4: '))

n1=int(input('Enter a number: '))
n2=int(input('Enter another number: '))

if choice==1:
    result=n1+n2
    print(result)

elif choice==2:
    result=n1*n2
    print(result)

elif choice==3:
    result=n1-n2
    print(result)
elif choice==4 :
    result=n1/n2
    print(result)
else:
    print('Please enter a valid choice')


l=[1,2,3,4,5,6,7,8]
k=list(set(l))
k.sort()
print(k[-1])