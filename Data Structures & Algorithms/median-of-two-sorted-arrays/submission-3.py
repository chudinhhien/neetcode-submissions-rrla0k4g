class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        # Hướng tư duy
        # nums1 và nums2 liên hệ như thế nào : (tư duy lúc đầu chưa liên hệ được)
        # median thực chất là phần tử ở giữa nếu m + n là lẻ và 
        # là tbc của 2 phần tử ở giữa nếu m + n là chẵn 
        # Gọi i là nhát chém của mảng nums1 sao cho từ l1 -> i nằm bên trái của mảng tổng
        # -> j = (m + n + 1) // 2 - i
        # -> tìm được mối liên hệ giữa nums1 và nums2
        # gọi maxL1, minL1 là 2 phần tử 2 bên nhát chém i
        # gọi maxL2, minL2 là 2 phần tử 2 bên nhát chém j
        # maxL1 > minL2 -> dịch nhát cắt i xuống
        # maxL2 > minL1 -> dịch nhát cắt i lên 

        A, B = nums1, nums2

        if len(B) < len(A):
            A, B = B, A
        
        total = len(nums1) + len(nums2)

        half = total // 2

        l, r = 0, len(A) - 1

        while True:
            i = (l + r) // 2
            j = half - i - 2

            Aleft = A[i] if i >= 0 else float("-infinity")
            Aright = A[i + 1] if i + 1 < len(A) else float("infinity")
            Bleft = B[j] if j >= 0 else float("-infinity")
            Bright = B[j + 1] if j + 1 < len(B) else float("infinity")

            if Aleft <= Bright and Bleft <= Aright:
                if total % 2 == 0:
                    return (max(Aleft, Bleft) + min(Aright, Bright)) / 2
                else:
                    return min(Aright, Bright)
            elif Aleft > Bright:
                r = i - 1
            else:
                l = i + 1 