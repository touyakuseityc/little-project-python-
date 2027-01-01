def SelectionSort_maybe(numbers):
    for i in range(len(numbers)):
        for j in range(i+1,len(numbers)):
            if numbers[i]>numbers[j]:
                a=numbers[i]
                numbers[i]=numbers[j]
                numbers[j]=a
    return numbers
