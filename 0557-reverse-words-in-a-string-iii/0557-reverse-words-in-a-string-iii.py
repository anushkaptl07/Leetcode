class Solution:
    def reverseWords(self, s: str) -> str:
        wor = s.split(" ")

        for i in range(len(wor)):
            wor[i] = wor[i][::-1]

        return " ".join(wor)