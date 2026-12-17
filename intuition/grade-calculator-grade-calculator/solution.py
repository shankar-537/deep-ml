def final_grade(scores, weights):
    # scores: one per piece of work, e.g. [80, 90, 70]
    # weights: how much each one counts, e.g. [20, 30, 50]
    # return one final grade
    
    denominator = 0
    numerator = 0
    
    for i,j in zip(scores, weights):
        numerator += (i*j)  
        denominator += j
    
    return (numerator/denominator)
