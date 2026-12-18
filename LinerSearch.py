def LinerSerch(numbers,target):
    num=0
    for number in numbers:
        num+=1
        if number==target:
            return num
    return -1