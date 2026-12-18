def BubbleSort(numbers):
    while 1:
        key=False
        for i in range(len(numbers)-1):
            if numbers[i]>numbers[i+1]:
                a=numbers[i]
                numbers[i]=numbers[i+1]
                numbers[i+1]=a
                key=True

        if key==False:
            return numbers