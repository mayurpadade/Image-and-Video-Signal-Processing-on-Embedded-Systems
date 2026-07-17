# Exercise 2.3.2
a = 1
 # this is automatically created as an integer number

b = float ( a )
# this line is what is called casting a variable as a specific type , in this case as
# a float instead of an integer
c = 27.39
d = int ( c )
e = 6
# dividing those numbers will produce different results
c_e = c / e
d_e = d / e
print ( c_e )
print ( d_e )

# casting d_e as an integer after the calculation would cause an even bigger difference
# than what we already have at this point
print(int(d_e))
