class Solution:
    def average(self, salary: list[int]) -> float:
        val = max(salary) + min(salary)
        return (sum(salary)-val) / (len(salary)-2)
