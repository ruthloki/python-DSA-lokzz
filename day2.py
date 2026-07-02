# arr=[1,2,3,4,5,6,7,8,9,10]
# target=10
# left=0
# right=len(arr)-1

# while left < right:
#     total=arr[left]+arr[right]
#     if total==target:
#        print("found",arr[left],arr[right])
#        break
#     elif total<target:
#        left+=1
#     else:
#        right-=1
# arr = [-1, 0, 1, 2, -1, -4]
# arr.sort()

# result = []
# target = 0

# for i in range(len(arr)):
#     if i > 0 and arr[i] == arr[i - 1]:
#         continue  # skip duplicates

#     left = i + 1
#     right = len(arr) - 1

#     while left < right:
#         total = arr[i] + arr[left] + arr[right]

#         if total == target:
#             result.append([arr[i], arr[left], arr[right]])

#             left += 1
#             right -= 1

#             while left < right and arr[left] == arr[left - 1]:
#                 left += 1
#             while left < right and arr[right] == arr[right + 1]:
#                 right -= 1

#         elif total < target:
#             left += 1
#         else:
#             right -= 1

# print(result)
class Solution:
    def threeSumClosest(self, nums, target):
        nums.sort()
        closest = nums[0] + nums[1] + nums[2]

        for i in range(len(nums) - 2):
            left = i + 1
            right = len(nums) - 1

            while left < right:
                total = nums[i] + nums[left] + nums[right]

                if abs(target - total) < abs(target - closest):
                    closest = total

                if total < target:
                    left += 1
                elif total > target:
                    right -= 1
                else:
                    return total

        return closest


# testing locally
sol = Solution()
print(sol.threeSumClosest([-1, 2, 1, -4], 1))