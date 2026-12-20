class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        maxi = float("-inf")
        mini = float("inf")
        for num in prices:
            mini = min(num, mini)
            prof = num - mini
            maxi = max(prof, maxi)
        return maxi
        