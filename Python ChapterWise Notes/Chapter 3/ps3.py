# detect double spaces in a string

fullname = "D  Seth"
cnt = fullname.count("  ")

print("Current Full Name : " + fullname)
if cnt > 0 :
    print("double space detected")


# Replace the double space from problem 3 with single spaces.
print("Fixed Full Name : " + fullname.replace("  ", " "))