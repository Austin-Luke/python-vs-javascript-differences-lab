# Austin Berndlmaier
# Python vs. JavaScript Lab
# ______________________________________________________________________________________________ #

#Exercise 1:

# Write a method that accepts a name from the user and then returns it. Here’s the javascript:

# const getName = () => {
#   let name = prompt("what is your name?");
#   return name;
# };


user_input = input('Please enter your name: ')
print("Hello, " + user_input + "!")

# ______________________________________________________________________________________________ #

# Exercise 2: 

# Write a method that reverses a string. Here’s the javascript:


# const reverseIt = () => {
#   let string = "a man, a plan, a canal, frenemies!";

#   let reverse = "";

#   for (let i=0; i < string.length; i++) {
#     reverse += string[string.length - (i+1)];
#   };

#   alert(reverse);
# };


originalString = "a man, a plan, a canal, frenemies!"
reversedString = originalString[::-1]
print(reversedString)

# ______________________________________________________________________________________________ #

# Exercise 3:

# Write a method that swaps the values of two variables around. Here’s the javascript:

# const swapEm = () => {
#   let a = 10;
#   let b = 30;
#   let temp;

#   temp = b;
#   b = a;
#   a = temp;

#   alert("a is now " + a + ", and b is now " + b);
# };


a = 10
b = 30

a, b = b, a

print(a, b)

# ______________________________________________________________________________________________ #

# Exercise 4:

# Write a method that multiplies all numbers in a given array/list and returns the final product. Here’s the javascript:

# const multiplyArray = (ary) => {
#   if (ary.length == 0) { return 1; };

#   let total = 1;
#   // let total = ary[0];

#   for (let i=0; i < ary.length; i++) {
#     total = total * ary[i];
#   };

#   return total;
# };


numbers = [2, 3, 4, 5]
product = 1
for num in numbers:
    product *= num
print(product)

# ______________________________________________________________________________________________ #

# Exercise 5:

# Write a method that takes a number argument and returns “fizz” if the number is divisible by three, “buzz” if the number is divisible by five, and “fizzbuzz” if it’s divisible by both. Here’s the javascript:

# const fizzbuzzer = (x) => {
#   if( x%(3*5) == 0 ) {
#     return 'fizzbuzz'
#   } else if( x%3 == 0 ) {
#     return 'fizz'
#   } else if ( x%5 == 0 ) {
#     return 'buzz'
#   } else {
#     return 'archer'
#   }
# }


num = 30

if num % 15 == 0:
    print('fizzbuzz')
elif num % 3 == 0:
    print('fizz')
elif num % 5 == 0:
    print('buzz')
else: 
    print('archer')

# ______________________________________________________________________________________________ #

# Exercise 6:

# Write a method that finds the fibonacci number at the nth position and returns it. Here is the javascript:

# const nthFibonacciNumber = () => {
#   let fibs = [1, 1];
#   let num = prompt("which fibonacci number do you want?");

#   while (fibs.length < parseInt(num)) {
#     let length = fibs.length;
#     let nextFib = fibs[length - 2] + fibs[length - 1];
#     fibs.push(nextFib);
#   }

#   alert(fibs[fibs.length - 1] + " is the fibonacci number at position " + num);
# };


nthFibPosStr = input('Please enter a whole number: ')

nthFibPosInt = int(nthFibPosStr)

n = nthFibPosInt

fibSeqTracker = []

while n > 0:
    amtToAdd = 1
    fibSeqTracker.append(amtToAdd)
    n -= 1
# print(fibSeqTracker)

fibSeqVals = []

a = 0
b = 1
c = a + b

fibSeqVals.append(a)
fibSeqVals.append(b)
fibSeqVals.append(c)

# print(fibSeqVals)

for x in fibSeqTracker:
    a = b
    b = c
    c = a + b
    fibSeqVals.append(c)

# print(fibSeqVals)
print('The value of the Fibonacci Sequence at the position of (' + str(nthFibPosInt) + ') is ' + str(fibSeqVals[nthFibPosInt]) + '.')

# ______________________________________________________________________________________________ #

# Exercise 7:

# Write a method that searches through an array/list for a value and returns true or false depending on whether or not the value is present in the array/list. Here is the javascript:

# const searchArray = (array, value) => {
#   for(let i = 0; i < array.length-1; i++) {
#     if(array[i] == value) {
#       return true;
#       break;
#     }
#   }
#   return -1;
# };


valueList = [5, 10, 'pizza', 'stromboli', 15, 20, 'calzone', 'panzarotti', 25, 30]

for index in range(len(valueList)):

    if valueList[index] == 25:
        print('true')
    else:
        print('false')

# ______________________________________________________________________________________________ #

# Exercise 8:

# Write a method that checks whether or not a string is a palindrome. Here is the javascript:

# const isPalindrome = (str) => {
#   for(let i = 0; i < str.length/2; i++){
#     if(str[i] != str[str.length-i-1]){
#       return false;
#       break;
#     }
#   }
#   return true;
# };


originalString = 'racecar'

reversedString = originalString[::-1]

if originalString == reversedString:
    print("'" + originalString + "'" + ' is a palindrome!')
else:
    print("Error: " + originalString + " is not a palindrome")

# ______________________________________________________________________________________________ #

# Exercise 9:

# Write a method that checks whether or not an array/list has any duplicates. Here is the javascript:

# const hasDupes = (arr) => {
#   let obj = {};
#   for (i = 0; i < arr.length; i++) {
#     if(obj[arr[i]]) {
#       return true;
#     }
#     else {
#       obj[arr[i]] = true;
#     }
#   }
#   return false;
# };


dupeList = [2, 5, 8, 2, 12, 15, 2, 5, 20, 2, 24, 5, 36]

if len(dupeList) != len(set(dupeList)):
    print('This list has duplicate values.')
else: 
    print('This list contains only unique values!')

# 'set' builds collections of unique elements.
# We can manipulate that into a conditional statement for our list's evaluation!
