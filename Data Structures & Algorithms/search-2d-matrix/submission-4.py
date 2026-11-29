class Solution:
    def binary(self, l , r, nums, target) -> int:
        if l > r:
            return -1
        mid = l + (r-l) // 2
        if nums[mid] == target:
            return mid
        if nums[mid] > target:
            return self.binary(l, mid-1, nums, target)
        if nums[mid] < target:
            return self.binary(mid+1, r, nums, target)
    def binarySearchRow(self, l, r, matrix, target) -> List[int]:
        if l > r:
            return None
        mid = l + (r-l) // 2
        midRow = matrix[mid]
        if midRow[0] <= target and midRow[-1] >= target:
            return midRow
        if midRow[-1] < target:
            return self.binarySearchRow(mid + 1, r, matrix, target)
        if midRow[0] > target:
            return self.binarySearchRow(l, mid-1, matrix, target)

    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        # log (m) + log (n)
        # binary search rows first (using index 0 and index len(row) - 1 as range) log m
        # once you know the row, binary search the inidividal row log n
        row = self.binarySearchRow(0, len(matrix) - 1, matrix, target)
        if not row:
            return False
        else:
            print(row)
            val = self.binary(0, len(row) - 1, row, target)
            return val != -1