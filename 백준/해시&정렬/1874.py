import sys
input = sys.stdin.readline

n = int(input())
s = [int(input()) for _ in range(n)]
ans = ['+']
sample = [1]

current = 1
for i in s:
    if sample and i == sample[-1]:
        ans.append('-')
        sample.pop()
    elif not sample or i > sample[-1]:
        while (not sample or i > sample[-1]):
            current += 1
            sample.append(current)
            ans.append('+')
        ans.append('-')
        sample.pop()
    else:
        print('NO')
        exit()

print('\n'.join(a for a in ans))