class Solution:
    def shiftingLetters(self, s: str, shifts: list[int]) -> str:
        g = ""
        total = 0

        for i in range(len(s)-1, -1, -1):
            total += shifts[i]
            total %= 26

            g += chr((ord(s[i]) - ord('a') + total) % 26 + ord('a'))

        return g[::-1]