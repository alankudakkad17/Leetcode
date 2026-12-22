class Solution:
    def repeatedSubstringPattern(self, s: str) -> bool:
         return s in (s + s)[1:-1]


##Another sol

class Solution:
    def repeatedSubstringPattern(self, s: str) -> bool:
        n=len(s)
        for i in range(1, n):
            sub=s[:i]
            if n % i == 0:
                if sub * (n // i)==s:
                    return True
        return False
