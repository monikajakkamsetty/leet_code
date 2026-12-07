class Solution(object):
    def duplicateZeros(self, arr):
        """
        :type arr: List[int]
        :rtype: None Do not return anything, modify arr in-place instead.
        """
        result=[]
        for i in range(len(arr)):

            result.append(arr[i])
            if arr[i]==0:
                result.append(0)
        for i in range(len(arr)):
            arr[i]=result[i]

        