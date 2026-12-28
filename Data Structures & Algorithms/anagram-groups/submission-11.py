class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        #make a results map that contains the groups of lists
        res = defaultdict(list)

        #loop through each word
        for s in strs:
            #make a hashmap for each string count the freq of characters
            freq = [0] * 26
            for c in s: #loop through every character
                freq[ord(c) - ord("a")] += 1 #increment that character
            res[tuple(freq)].append(s) #append the words that match char counts (list is non-hashable)
        return list(res.values()) #return as a list