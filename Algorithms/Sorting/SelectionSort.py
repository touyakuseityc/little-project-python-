def SelectionSort(numbers):
    for i in range(len(numbers)):
        num=i
        for j in range(i+1,len(numbers)):
            if numbers[num]>numbers[j]:
                num=j
        a=numbers[num]
        numbers[num]=numbers[i]
        numbers[i]=a
    return numbers