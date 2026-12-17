# 2. Write a program to fill in a letter template given below with name and date.

name = input("enter your name \t")
date = input("enter the date \t")

letter = "Dear " + name+ ",\nYou are selected! \n" + date
print(letter)