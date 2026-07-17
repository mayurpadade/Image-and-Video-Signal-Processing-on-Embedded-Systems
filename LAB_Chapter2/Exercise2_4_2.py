# Exercise 2.4.2
# rewrite the following text as code with all necessary variables in both variants of
# chained statements :# The final score of the exam depends on how many of the 100 total reachable points you# have reached . If you got at least 90 points , you get an A , for 75 points you get a B .
# 60 points get awarded with a C , 50 with a D , 40 with an E and if you scored less than 40
#points you get an F and therefore failed the exam .

# Now add another case where the program should print out an error message when the
 # score is >100 or <0 and compare the amount of time you need for that small modification
# in both variants 

 # chained statements :
score =-5
if score>100 or score<0:
    print("Invalid Score")
else:
    if score>=90 :
        print("Grade : A")
    else:
        if score>=75 :
            print("Grade : B")
        else:
            if score>=60:
                print("Grade : C")
            else :
                if score>=50:
                    print("Grade : D")
                else :
                    if score>=40:
                        print("Grade :E")
                    else:
                        print("Grade : F, Failed")


#ELIF Chained statements
if score>100 or score<0:
    print("Invalid Score")
elif score>=90:
    print("A")
elif score>=75:
    print("B")
elif score>=60:
    print("C")
elif score>=50:
    print("D")
elif score>=40:
    print("E")
else:
    print("Fail")