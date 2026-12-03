class Solution:
    def maximumWealth(self, accounts: list[list[int]]) -> int:
        y = 0
        for i in range(0,len(accounts)):
            s = sum(accounts[i]) 
            if s>y:
                y = s
        return y