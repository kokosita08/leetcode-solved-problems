class Solution(object):
    def lengthOfLongestSubstring(self,s):
        left = 0 
        sbustring_set = set()
        max_length = len(sbustring_set)
        
        for right in range(len(s)):
            while s[right] in sbustring_set:
                sbustring_set.remove(s[left])
                left += 1
            sbustring_set.add(s[right])
            max_length = max(max_length,len(sbustring_set))
        return max_length
