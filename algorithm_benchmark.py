"""Instrumented stable merge sort with comparison and move counts."""

def merge_sort(values):
    comparisons=moves=0
    def sort(sequence):
        nonlocal comparisons,moves
        if len(sequence)<=1: return sequence
        pivot=len(sequence)//2
        left,right=sort(sequence[:pivot]),sort(sequence[pivot:])
        out=[]; i=j=0
        while i<len(left) and j<len(right):
            comparisons+=1
            if left[i]<=right[j]: out.append(left[i]); i+=1
            else: out.append(right[j]); j+=1
            moves+=1
        out.extend(left[i:]); out.extend(right[j:]); moves+=len(left)-i+len(right)-j
        return out
    result=sort(list(values))
    return result,comparisons,moves

def analyze(data):
    rows=[]
    for array in data["arrays"]:
        result,comparisons,moves=merge_sort(array["values"])
        rows.append({"id":array["id"],"sorted":result,"comparisons":comparisons,"moves":moves,
                     "verified":result==sorted(array["values"])})
    return {"benchmarks":rows}
