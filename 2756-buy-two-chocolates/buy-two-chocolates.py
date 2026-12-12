class Solution:
    def buyChoco(self, prices: List[int], money: int) -> int:
        xprices = sorted(prices)
        yprices=xprices[0]+xprices[1]
        for price in xprices:
            if yprices<=money:
                return money-yprices
            else:
                return money