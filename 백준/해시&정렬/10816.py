import sys
from collections import Counter

input = sys.stdin.readline

N = int(input())
cards = list(map(int, input().split()))
M = int(input())
targets = list(map(int, input().split()))

cnt = Counter(cards)
print(" ".join(str(cnt[target]) for target in targets))