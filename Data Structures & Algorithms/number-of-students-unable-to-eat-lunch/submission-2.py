# class Solution:
#     def countStudents(self, students: List[int], sandwiches: List[int]) -> int:

#         #length of both array always going to be same
#         n = len(students)
#         q = deque(students)

#         res = n

#         for sandwich in sandwiches:
#             count = 0
#             while count < n and q[0] != sandwich:
#                 curr = q.popleft()
#                 q.append(curr)
#                 count += 1
#             if q[0] == sandwich:
#                 q.popleft()
#                 res -= 1
#             else:
#                 break
#         return res

class Solution:
    def countStudents(self, students: List[int], sandwiches: List[int]) -> int:
        res = len(students)
        cnt = Counter(students)
        #we maintain this counter like hashmpa
       #we maintain this counter like hashmap for all iterables
        #order of sanwiches matters
        #order of students does not
        for s in sandwiches:
            if cnt[s] > 0:
                res -= 1
                cnt[s] -= 1
            else:
                break

        return res
         










        