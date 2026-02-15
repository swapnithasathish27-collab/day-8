import numpy as np

# Step 1: Create a 5×3 array of random integers between 50 and 100
scores = np.random.randint(50, 101, size=(5, 3))

# Step 2: Calculate column-wise mean (mean of each subject)
subject_means = scores.mean(axis=0)

# Step 3: Subtract the mean from the original scores using broadcasting
centered_scores = scores - subject_means

# Step 4: Print results
print("Original Scores:\n", scores)
print("\nSubject-wise Mean:\n", subject_means)
print("\nCentered (Normalized) Scores:\n", centered_scores)
