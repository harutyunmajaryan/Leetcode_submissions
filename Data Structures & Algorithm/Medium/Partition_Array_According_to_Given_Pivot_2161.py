class Solution(object):
    def pivotArray(self, nums, pivot):
        """
        :type nums: List[int]
        :type pivot: int
        :rtype: List[int]
        """

        array = []
        counter = 0
        for num in nums:
            if num < pivot:
                array.append(num)
            elif num == pivot:
                counter += 1
            
        for i in range(counter):
            array.append(pivot)
       
        for num in nums:
            if num > pivot:
                array.append(num)
        
        return array
