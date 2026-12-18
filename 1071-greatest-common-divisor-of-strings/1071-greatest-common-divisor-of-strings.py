class Solution:
    def gcdOfStrings(self, str1: str, str2: str) -> str:
        from math import gcd

class Solution:
    def gcdOfStrings(self, str1: str, str2: str) -> str:
        m, n = len(str1), len(str2)
        size = gcd(m, n)
        block = str1[:size]

        if block * (m // size) == str1 and block * (n // size) == str2:
            return block
        return ""