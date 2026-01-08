N = input()
S = input()

Numbers = list(map(int, S.split(" ")))
Numbers.sort()

CenterNum = int(N) // 2

print(Numbers[CenterNum])
