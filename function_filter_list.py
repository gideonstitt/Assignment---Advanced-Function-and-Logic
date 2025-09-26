#!/usr/bin/env python
# coding: utf-8

# In[6]:


def listfilter(input, threshold): #define the function and inputs
    result = [] #create an empty list to store the output of the function
    for x in input:
        if x <= threshold: #looks at each element of input and assesses if it it <= to the threshold value
            result.append(x) #if the element meets the above criteria, it is appended to the newly created result list
    return result #returns the new list of filtered values

example = [1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16] #example list of numbers
print(listfilter(example, 11)) #print the output filtered up to 11


# In[ ]:




