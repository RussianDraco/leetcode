class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        l1 = len(nums1)
        l2 = len(nums2)

        i1 = -1
        i2 = -1

        if ((l1 + l2) % 2) == 0:
            penlast_incr_1 = None
            last_incr_1 = None

            for i in range(((l1 + l2) // 2) + 1):
                if i1 + 1 >= l1:
                    i2 += 1
                    penlast_incr_1, last_incr_1 = last_incr_1, False
                    continue
                if i2 + 1 >= l2:
                    i1 += 1
                    penlast_incr_1, last_incr_1 = last_incr_1, True
                    continue

                if nums1[i1 + 1] <= nums2[i2 + 1]:
                    i1 += 1
                    penlast_incr_1, last_incr_1 = last_incr_1, True
                else:
                    i2 += 1
                    penlast_incr_1, last_incr_1 = last_incr_1, False
            
            if last_incr_1 and penlast_incr_1:
                return (nums1[i1] + nums1[i1 - 1]) / 2
            if not last_incr_1 and not penlast_incr_1:
                return (nums2[i2] + nums2[i2 - 1]) / 2

            return (nums1[i1] + nums2[i2]) / 2

        else:
            last_incr_1 = None

            for i in range(((l1 + l2) // 2) + 1):
                if i1 + 1 >= l1:
                    i2 += 1
                    last_incr_1 = False
                    continue
                if i2 + 1 >= l2:
                    i1 += 1
                    last_incr_1 = True
                    continue

                if nums1[i1 + 1] <= nums2[i2 + 1]:
                    i1 += 1
                    last_incr_1 = True
                else:
                    i2 += 1
                    last_incr_1 = False

            return nums1[i1] if last_incr_1 else nums2[i2]