class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        string=""
        i=0
        while i < len(word1) or i <len(word2):
            if i<len(word1):
                string=string + word1[i]
            if i<len(word2):
                string=string+word2[i]
            i=i+1
        return string

        