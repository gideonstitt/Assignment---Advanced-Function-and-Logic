#!/usr/bin/env python
# coding: utf-8

# In[7]:


def innerlist_plus_one(input): #define the function
    temp = input #creates a local variable of the top list. This will keep being reassigned deeper with each step

    while any(isinstance(i, list) for i in temp): #looks at the contents of temp to see if it contains any sublists.
                                                  #This will keep looping until temp contains no more lists
        for i in temp:
            if isinstance(i, list): #if there is a sublist within temp, this reassigns the sublist as temp
                temp = i
                break
    return [x + 1 for x in temp] #adds 1 to each element of the innermost list

input_list = [1, 2, 3, 4, [5, 6, 7, [8, 9, [10, 11, 12, [13, 14, 15]]]]] #example of multiple levels of sublist
print(innerlist_plus_one(input_list)) #prints the output


# In[ ]:




