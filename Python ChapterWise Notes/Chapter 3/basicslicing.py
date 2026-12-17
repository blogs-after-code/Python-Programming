
# slicing with skip value
empl = "RAKESH"
sEmpl = empl[0:6:2]
# word[start : stop : step]
# print indices 0 , 0+2, 0+2+2, 0+2+2+2(not vaid)
print(sEmpl)

letter = "ABCDEFGHIJKL"
print(letter[:7]) # 0 se 7 tak but not include 7
print(letter[1:]) # 1 se le ke end tak
print(letter[0:4]) #  starts from index 0 and goes upto index 4 but does not include index 4