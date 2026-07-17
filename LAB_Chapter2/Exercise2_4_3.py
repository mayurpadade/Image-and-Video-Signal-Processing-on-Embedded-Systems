# Exercise 2.4.3
# What is the output of the following code ?

# for loop :
string = " testing some for loops "
count = 0
for x in string :
    if x == "o" :
        count += 1
print ( count )
# while loop :
x = 1
while x < 10:
    if x % 2 == 0:
        print ( str (x) + " is an even number " )
    else :
        print ( str (x) + " is an odd number " )
    x += 1