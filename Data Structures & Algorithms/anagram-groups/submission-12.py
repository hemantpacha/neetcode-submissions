class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        #loop through each s in strs
        #loop through each c in s
        #count freq of each character
        #append the matching char counts to res hashmap using freq vals as key
        res = defaultdict(list)
        for s in strs:
            freq = [0] * 26
            for c in s:
                freq[ord(c) - ord("a")] += 1
            res[tuple(freq)].append(s)
        return list(res.values())