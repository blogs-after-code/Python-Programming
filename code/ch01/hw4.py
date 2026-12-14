import os
# it is built in module which is used to perform operations on files and directories (no need for pip install os)
path = '/run/media/DivyanshSeth/HDD/Python Programming'
for item in os.listdir(path):
    print(item)