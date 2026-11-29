import numpy as np

def create_sequence(start: float, stop: float, param: float, kind: str) -> np.ndarray:
    """
    Returns a 1D float64 array containing the requested sequence.
    
    """
    if kind == 'arange':
        arr = np.arange(start,stop, param, dtype='float')
    if kind == 'linspace':
        arr = np.linspace(start,stop,param,dtype='float')
    return arr
