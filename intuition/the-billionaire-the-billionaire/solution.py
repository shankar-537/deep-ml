
def typical_person(salaries):
    # salaries: one number per person in the room, in thousands
    # return the salary of a typical person
    
    p_sorted = sorted(salaries)
    n = len(salaries)

    if n%2==0:
        return (p_sorted[(n//2)-1] + p_sorted[n//2])/2
    else:
        return (p_sorted[(n-1)//2])

    
