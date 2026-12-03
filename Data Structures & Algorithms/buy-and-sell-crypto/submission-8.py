class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # ans = 0
        # for i in range(len(prices)):
        #     for j in range(i+1,len(prices)):
        #         if prices[j] > prices[i]:
        #             ans = max(ans, prices[j] - prices[i])
        # return ans

        minPrice = prices[0]
        res = 0

        for j in range(1, len(prices)):
            if prices[j] > minPrice:
                res = max(res, prices[j] - minPrice)
            minPrice = min(minPrice, prices[j])
        
        return res

        # tìm điểm nghẽn bottle neck
        # nhìn thấy ngay duyệt thừa prices[j] <= prices[i]
        # đứng từ i nhìn lên j -> khi i thay đổi thì liên tục j phải thay đổi
        # ngược lại nếu đứng từ j nhìn xuống luôn chỉ có 1 tập cố định từ 0 -> j-1 
        # => Cần phải đứng từ j tìm kiếm những giá trị nhỏ nhất
        # mỗi lần đứng từ j cần phải xem trong quá khứ prices[i] nào nhỏ nhất
