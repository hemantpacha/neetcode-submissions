class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        #make a results map that contains the groups of lists
        res = defaultdict(list)

        #loop through each word
        for s in strs:
            #make a hashmap for each string count the freq of characters
            freq = [0] * 26
            for c in s:
                freq[ord(c) - ord("a")] += 1
            res[tuple(freq)].append(s)
        return list(res.values())