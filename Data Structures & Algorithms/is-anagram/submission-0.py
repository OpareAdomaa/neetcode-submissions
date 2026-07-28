class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        
        count = {}
        for char in s:
            if char in count:
                count[char] = count[char] + 1
            else:
                count[char] = 1

        counter = {}
        for char in t:
            if char in counter:
                counter[char] = counter[char] + 1
            else:
                counter[char] = 1        

        return count == counter