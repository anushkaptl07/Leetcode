class Solution:
    def check(self, a: str, b: str):
        mp1 = {}
        mp2 = {}

        for i in range(len(a)):
            if a[i] in mp1:
                if mp1[a[i]] != b[i]:
                    return False
            else:
                mp1[a[i]] = b[i]

            if b[i] in mp2:
                if mp2[b[i]] != a[i]:
                    return False
            else:
                mp2[b[i]] = a[i]

        return True

    def findAndReplacePattern(self, words: list[str], pattern: str) -> list[str]:
        ans = []

        for i in range(len(words)):
            if self.check(words[i], pattern):
                ans.append(words[i])

        return ans