class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:

        num_map = defaultdict(int)
        for num in nums:
            num_map[num] += 1

        num_list = sorted(num_map.items(), key=lambda x: x[1])

        k_list = []
        while len(k_list) < k:
            k_list.append(num_list.pop()[0])
        return k_list


