#!/usr/bin/env python
# coding: utf-8

# In[3]:


def innerlist_plus_one(input): #define the function
    for i in input: #looks at the contents of input
        if isinstance(i, list): #checks if any of the contents are a sublist
            return innerlist_plus_one(i) #if there are sublists, it calls the function again on the sublist to reassess
    return [x + 1 for x in input] #once we are at the innermost list, adds 1 to each element of that list

input_list = [1, 2, 3, 4, [5, 6, 7, [8, 9, [10, 11, 12, [13, 14, 15]]]]] #example of multiple levels of sublist
print(innerlist_plus_one(input_list)) #print the output


# In[ ]:




