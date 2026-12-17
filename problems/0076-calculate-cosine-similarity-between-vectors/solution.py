import numpy as np
import math

def cosine_similarity(v1, v2):
    """
    Calculate the cosine_similarity of two vectors.
    Args:
        vec1 (numpy.ndarray): 1D array representing the first vector.
        vec2 (numpy.ndarray): 1D array representing the second vector.
    Returns:
        The cosine_similarity of the two vectors.
    """
    # Implement your code here
    
    if(v1.ndim != v2.ndim):
        raise ValueError
    
    else:
        numerator = 0
        sum_a2 = 0
        sum_b2 = 0
        for i,j in zip(v1,v2):
            numerator += (i*j)
            sum_a2 += i**2
            sum_b2 += j**2
        
        denominator = math.sqrt(sum_a2 * sum_b2)

        return numerator/denominator
