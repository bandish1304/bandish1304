class Solution:
    def merge(self, nums1: list[int], m: int, nums2: list[int], n: int) -> None:
        """
        Do not return anything, modify nums1 in-place instead.
        """
        # so first create an insert pointer
        insert = m + n -1

        # Now do the while loop and check if the number in m is greter than
        # put that first otherwise put number from n first

        while m > 0 and n > 0:
            if nums1[m-1] > nums2[n-1]:
                nums1[insert] = nums1[m-1]
                m -= 1
            else:
                nums1[insert] = nums2[n-1]
                n -= 1
            insert -= 1

        while n > 0:
            nums1[insert] = nums2[n-1]
            n -= 1
            insert -= 1