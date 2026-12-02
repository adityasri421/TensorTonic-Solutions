import numpy as np

def row_summary(data: list, threshold: float) -> np.ndarray:
    """
    Returns a float64 array of shape (3, m, n): mask, any-row, all-row.
    """
    
    arr = np.array(data,dtype='float')

    row = np.where(arr >threshold,1,0)
    any_mask = np.any(arr>threshold,axis=1)[:,None]
    all_mask = np.all(arr>threshold,axis=1)[:,None]

    any = np.where(any_mask,arr,0)
    all = np.where(all_mask,arr,0)

    return np.stack([row,any,all],axis=0)
    
