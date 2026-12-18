import numpy as np
import math

def gradient_direction_magnitude(gradient: list) -> dict:
    """
    Calculate the magnitude and direction of a gradient vector.
    
    Args:
        gradient: A list representing the gradient vector
    
    Returns:
        Dictionary containing:
        - magnitude: The L2 norm of the gradient
        - direction: Unit vector in direction of steepest ascent
        - descent_direction: Unit vector in direction of steepest descent
    """
    
    magnitude = math.sqrt(sum([i**2 for i in gradient]))

    direction = [gradient[i]/magnitude if (magnitude != 0) else 0 for i in range(len(gradient))]

    descent_direction = [(-1)*i for i in direction]

    return {'magnitude': magnitude, 'direction': direction, 'descent_direction': descent_direction}