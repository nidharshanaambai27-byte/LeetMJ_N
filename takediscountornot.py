class Solution:
    def check_coupon(self, n, x, y, prices):
        # Calculate total without coupon
        total_without_coupon = sum(prices)
        
        # Calculate total with coupon
        # After discount, each item costs max(0, price - y)
        discounted_total = sum(max(0, price - y) for price in prices)
        total_with_coupon = x + discounted_total
        
        # Compare and return result
        if total_with_coupon < total_without_coupon:
            return "COUPON"
        else:
            return "NO COUPON"