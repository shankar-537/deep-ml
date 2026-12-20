import numpy as np

def descriptive_statistics(data: list | np.ndarray) -> dict:
    """
    Calculate various descriptive statistics metrics for a given dataset.
    
    Args:
        data: List or numpy array of numerical values
    
    Returns:
        Dictionary containing mean, median, mode, variance, standard deviation,
        percentiles (25th, 50th, 75th), and interquartile range (IQR)
    """
    # Your code here
    values, counts = np.unique(data, return_counts=True)
    mode = values[np.argmax(counts)]
    p25, p50, p75 = np.percentile(data, [25, 50, 75])

    return {'mean': np.mean(data), 'median': np.median(data), 'mode': mode, 'variance': np.var(data), 'standard_deviation': np.std(data), '25th_percentile': p25, '50th_percentile': p50, '75th_percentile': p75, 'interquartile_range':p75-p25}