class Solution:
    def canMakeArithmeticProgression(self, arr: list[int]) -> bool:
        a = sorted(arr)
        d = a[1] - a[0]
        for i in range(1,len(a)):
            if a[i] - a[i-1] != d:
                return False
        return True
