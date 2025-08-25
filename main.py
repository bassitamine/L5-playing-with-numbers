number = int ( input ("Enter a number to be checked: "))
og = number
rev_num = 0

while number > 0:
    digit = number %10
    rev_num = (rev_num * 10) + digit
    number = number // 10

if og == rev_num:
    print("The number is a palindrome.")
else:
    print("The number is not a palindrome.")
Inum = int(input('Enter the larger number :'))
snum = int(input ('Enter the smaller number:'))
while (snum):
    num_store = snum
    snum = Inum % snum
    Inum = num_store

print('HFC of the given numbers is :', Inum)