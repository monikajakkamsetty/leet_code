class Solution(object):
    def digitFrequencyScore(self, n):
        """
        :type n: int
        :rtype: int
        """
        count={}
        while n>0:
            digit=n%10
            count[digit]=count.get(digit,0)+1
            n//=10

        sum=0
        for i,j in count.items():
            sum+=i*j
        return sum


