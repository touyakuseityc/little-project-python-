N,M=map(int,input().split())
numbers=[]
for i in range(M):
    x,y=map(int,input().split())
    numbers.append([x,y])
members=[]
for i in range(1,N+1):
    members.append(i)
ans = 0
for i in range(1 << N):
    bits = bin(i)[2:].zfill(N)[::-1]
    group = []
    for j in range(N):
        if bits[j] == "1":
            group.append(members[j])
    valid = True
    for j in range(len(group)):
        for k in range(j + 1, len(group)):
            if sorted([group[j], group[k]]) not in numbers:
                valid = False
                break
        if not valid:
            break
    if valid:
        ans = max(ans, len(group))
print(ans)