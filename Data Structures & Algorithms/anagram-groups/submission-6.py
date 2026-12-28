
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        #loop through each word
        #loop through each character in each word
        res = defaultdict(list)

        for s in strs:
            freq = [0] * 26
            for c in s:
                freq[ord(c) - ord("a")] += 1
            res[tuple(freq)].append(s)
        
        return list(res.values())
