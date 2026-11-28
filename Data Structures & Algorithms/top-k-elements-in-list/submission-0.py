class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counter = {}

        for num in nums:
            if num not in counter:
                counter[num] = 1 # add new key and count
            else : 
                counter[num] += 1 # update the counter

        return list(sorted(counter, key=counter.get, reverse = True))[:k]