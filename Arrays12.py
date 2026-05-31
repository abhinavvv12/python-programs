# best time to buy and sell stocks
def maxProfit(prices):
        # max_profit = 0
        # for i in range(0,len(prices)-1):
        #     profit = 0
        #     for j in range(len(prices)-1,i,-1):
        #         profit = prices[j] - prices[i]
        #         max_profit = max(profit,max_profit)

        # return max_profit

    min_price = float("inf")
    n = len(prices)
    max_profit = 0
    for i in range(n):
        min_price = min(prices[i],min_price)
        max_profit = max(prices[i]-min_price, max_profit)
    return max_profit
prices = [7,1,2,5,6,9]
print((maxProfit(prices)))
