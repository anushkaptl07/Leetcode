class Solution:
    def isVowel(self, c: str):
        if c == 'a' or c == 'e' or c == 'i' or c == 'o' or c == 'u':
            return True
        return False

    def maxVowels(self, s: str, k: int) -> int:
        i = 0
        j = k
        o = 0

        for w in range(0, k):
            if self.isVowel(s[w]):
                o += 1

        maxi = o

        for w in range(k, len(s)):
            if self.isVowel(s[w-k]):
                o -= 1

            if self.isVowel(s[w]):
                o += 1

            maxi = max(maxi, o)

        return maxi