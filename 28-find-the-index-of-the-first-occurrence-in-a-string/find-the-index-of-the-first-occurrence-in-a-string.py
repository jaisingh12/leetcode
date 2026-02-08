class Solution:
    def strStr(self, haystack: str, needle: str) -> int:
        for i in range(len(haystack)-len(needle)+1):
            if haystack[i:i + len(needle)] == needle:
                return i
        return -1

'''
class Solution:
    def strStr(self, haystack: str, needle: str) -> int:
        i = 0
        needle_len = len(needle)
        for j in range(len(haystack)):
            if haystack[j] == needle[i]:
                i+=1
                if i == needle_len:
                    return j - (needle_len-1)
            else:
                i=0
        return -1
'''		
