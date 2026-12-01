# https://leetcode.com/problems/best-time-to-buy-and-sell-stock/description

'''
You are given an array prices where prices[i] is the price of a given stock on
the ith day.

You want to maximize your profit by choosing a single day to buy one stock and
choosing a different day in the future to sell that stock.

Return the maximum profit you can achieve from this transaction. If you cannot
achieve any profit, return 0.

Example 1:

Input: prices = [7,1,5,3,6,4]
Output: 5
Explanation: Buy on day 2 (price = 1) and sell on day 5 (price = 6), profit =
6-1 = 5. Note that buying on day 2 and selling on day 1 is not allowed because
you must buy before you sell. Example 2:

Input: prices = [7,6,4,3,1]
Output: 0
Explanation: In this case, no transactions are done and the max profit = 0.

Constraints:

1 <= prices.length <= 10^5
0 <= prices[i] <= 10^4

'''


def leetcode_stock_trade_i():


    def maxProfit(prices):
        lowest = prices[0]
        maxProfit = 0
        # prices = [7, 1, 5, 3, 6, 4]
        for i in range(len(prices)): # i= 0
            profit = prices[i] - lowest # profit = 0 
            lowest = min(lowest,prices[i]) # lowest = 
            maxProfit = max(profit,maxProfit) # maxProfit = 

        return maxProfit
            
        # for loop for prices
                  # store the lowest prices in the past 
                  # calculate the profit
                  # maxProfit for answer
        #...
    
    
    prices = [7, 1, 5, 3, 6, 4]
    print("max profit : %d (ans 5)\n" % maxProfit(prices))
    prices = [7, 6, 4, 3, 0]
    print("max profit : %d (ans 0)\n" % maxProfit(prices))
    prices = [3, 2, 2, 7, 9, 1, 4]
    print("max profit : %d (ans 7)\n" % maxProfit(prices))

    # O()
    def maxProfit(prices):
        maxProfit = 0
        highest = prices[-1] # 4
        n = len(prices) 
    
        for i in range( n-1, -1 , -1): # [4, 6, 3, 5, 1, 7]
            profit = highest - prices[i] #  3
            highest = max(highest, prices[i]) # 6
            maxProfit = max(profit,maxProfit) # 3
            
    
        return maxProfit
    
    
    
    prices = [7, 1, 5, 3, 6, 4]
    print("max profit : %d (ans 5)\n" % maxProfit(prices))
    prices = [7, 6, 4, 3, 0]
    print("max profit : %d (ans 0)\n" % maxProfit(prices))
    prices = [3, 2, 2, 7, 9, 1, 4]
    print("max profit : %d (ans 7)\n" % maxProfit(prices))
    


def leetcode_lonest_substring_without_repeating():
    #https://leetcode.com/problems/longest-substring-without-repeating-characters/

    # Given a string s, find the length of the longest
    # substring
    #  without repeating characters.

    # Example 1:
    # Input: s = "abcabcbb"
    # Output: 3
    # Explanation: The answer is "abc", with the length of 3.

    # Example 2:
    # Input: s = "bbbbb"
    # Output: 1
    # Explanation: The answer is "b", with the length of 1.

    # Example 3:
    # Input: s = "pwwkew"
    # Output: 3
    # Explanation: The answer is "wke", with the length of 3.
    # Notice that the answer must be a substring, "pwke" is a subsequence and not a substring.

    # Constraints:

    # 0 <= s.length <= 5 * 10^4
    # s consists of English letters, digits, symbols and spaces
    # Don't use dict or set => list

    '''
    ASCII : 128 symbols
    
    '''

    # HW1130
    def lengthOfLongestSubstring(s):
        # time complexity : O(N)
        # space complexity : O(1) <= propotional to input size change 
        # 26 
        seen = [0] * 128
        # left = 0
        # while
            #
            # if seen[ord(c)] == 1:
                  #while(seen[ord(c)] == 1):
                    
             
        return -1

    print("%s : %d (ans 3)" %
          ("abcabcbbac", lengthOfLongestSubstring("abcabcbbac")))
    print("%s : %d (ans 1)" % ("bbbbb", lengthOfLongestSubstring("bbbbb")))
    print("%s : %d (ans 3)" % ("pwwkew", lengthOfLongestSubstring("pwwkew")))