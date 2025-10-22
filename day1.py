# 1929. Concatenation of Array

#         ans = []
#         num_len = len(nums)
#         done = False

#         for i in range(num_len):
            
#             if (i == num_len-1) and done == False:
#                 i = 0
#                 done = True
#             ans.append(nums[i])
        
#         for i in range(num_len):
#             ans.append(nums[i])
#         return ans


#217. Contains Duplicate  

        # sol = []
        # for num in nums:
        #     if num in sol:
        #         return True
        #     else:
        #         sol.append(num)
            
        # return False  

#242. Valid Anagram  
    #  l = []
    #  r = []
    #  a = []
     
    #  if len(r) != len(l):
    #     return false
    #  for c in s:
    #     l.append(c)
    #  for c in t
    #     r.append(c)

    
    #  for char in l:
    #     if char in r:
    #         a.append(char)
    #         r.clear(char)
    #  return true 
       