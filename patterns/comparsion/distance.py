def non_negitive(lst):
    result=[]
    for element in lst:
        if isinstance(element,int) and element >=0:
            result.append(element)
    return result   

print(non_negitive([1,2,'a','b']))
    