"""
Lesson 3: NumPy — The Math Engine of AI/ML
------------------------------------------
Why NumPy instead of normal Python lists?
1. Speed: NumPy runs in C and is 50x-100x faster on large data.
2. Vectorized math: Multiply/add an entire array at once (no loop needed!).
3. Dot product: How a real neural network layer multiplies inputs by weights.
"""

import numpy as np

# 1. Create a NumPy array
scores = np.array([10, 20, 30, 40])
print("Array:", scores)
print("Shape:", scores.shape)  # (4,) -> 4 items in 1D

# 2. Vectorized math (applies to EVERY item at once, no for-loop!)
print("Divided by 10:", scores / 10)
print("Doubled + 5:", scores * 2 + 5)

# 3. 2D Array (Matrix) — like a table of data (rows = samples, cols = features)
data = np.array([
    [1, 2, 3],
    [4, 5, 6],
])
print("2D shape (rows, cols):", data.shape)  # (2, 3)

# 4. Dot Product — how a Neuron combines multiple inputs with weights!
# Suppose a house has [size_sqft_in_1000s, bedrooms, age_years]
inputs = np.array([2.0, 3.0, 10.0])
weights = np.array([50.0, 20.0, -2.0])
bias = 10.0

# np.dot multiplies matching pairs and adds them up:
# (2.0*50.0) + (3.0*20.0) + (10.0*-2.0) = 100 + 60 - 20 = 140
prediction = np.dot(inputs, weights) + bias
print("Predicted house price ($k):", prediction)
