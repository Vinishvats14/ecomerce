import numpy as np
cimport numpy as np
cimport cython

@cython.boundscheck(False)
@cython.wraparound(False)
def calculate_scores(np.ndarray[np.float64_t, ndim=1] user_vector, 
                     np.ndarray[np.float64_t, ndim=2] item_matrix):
    
    cdef int n_items = item_matrix.shape[0]
    cdef int n_features = item_matrix.shape[1]
    cdef np.ndarray[np.float64_t, ndim=1] scores = np.zeros(n_items, dtype=np.float64)
    cdef int i, j
    cdef double dot_product
    
    for i in range(n_items):
        dot_product = 0.0
        for j in range(n_features):
            dot_product += user_vector[j] * item_matrix[i, j]
        scores[i] = dot_product
        
    return scores
