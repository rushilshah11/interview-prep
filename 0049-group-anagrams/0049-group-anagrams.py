class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        if strs == "":
            return [[""]]
        
        hash_sorted = defaultdict(list)

        for i in range(len(strs)):
            original = strs[i]
            sorted_word = "".join(sorted(strs[i]))
            hash_sorted[sorted_word].append(original)
            
        return list(hash_sorted.values())

            