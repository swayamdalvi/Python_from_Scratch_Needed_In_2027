s = set()
s.add(20)
s.add(20.0)
s.add('20') # length of s after these operations?
# 20 and 20.0 are considered equal in Python, so they will not be added as separate elements in the set. 
# However, '20' is a string and will be added as a separate element.
#  Therefore, the length of s after these operations will be 2.
print(len(s))