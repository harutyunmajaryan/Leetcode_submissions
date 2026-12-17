class Solution(object):
    def canBeEqual(self, target, arr):
        """
        :type target: List[int]
        :type arr: List[int]
        :rtype: bool
        """

        number_map1 = {}
        number_map2 = {}
        for num in target:
            if num not in number_map1:
                number_map1[num] = 1
            else:
                number_map1[num] += 1
        
        for num in arr:
            if num not in number_map2:
                number_map2[num] = 1
            else:
                number_map2[num] += 1

        for num in target:
            if num in number_map1 and num in number_map2 and number_map1[num] != number_map2[num]:
                return False
            else:
                pass        
        
        status = False
        if len(target) == len(arr):
            target = sorted(target, reverse = False)
            arr = sorted(arr, reverse = False)
            for number in target:
                if number in arr:
                    status = True
                else:
                    status = False
                    break

        return status   
