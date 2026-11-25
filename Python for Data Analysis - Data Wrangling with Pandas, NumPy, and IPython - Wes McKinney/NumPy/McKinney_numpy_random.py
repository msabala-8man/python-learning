
import numpy as np

# EXERCISE 1
# Set the random seed to 42.
# Generate an array of 10 random integers between 1 and 100 (inclusive).
# Generate an array of 5 random floating-point numbers between 0 and 1.
# Print both arrays.

np.random.seed(42)

arr = np.random.randint(1, 101, 10)
print(arr)

arr2 = np.random.random(5)
print(arr2)


# EXERCISE 2
# Create an array of customer IDs from 101 to 110.
# Randomly select 5 customers WITHOUT replacement.
# Randomly select 5 customers WITH replacement.
# Print both samples.

arr = np.arange(101, 111)
print(arr)

arr2 = np.random.choice(arr, 5, replace=False)
print(arr2)

arr3 = np.random.choice(arr, 5)
print(arr3)


# EXERCISE 3
# Generate 1000 random values from a normal distribution
# with a mean of 100 and a standard deviation of 15.
# Calculate and print the sample mean and standard deviation.
# Check whether the sample mean is within 1 unit of 100.
# Check whether the sample standard deviation is within 1 unit of 15.

arr = np.random.normal(100, 15, 1000)
print(arr)

print(np.mean(arr))
print(np.std(arr))

check_mean = ((np.mean(arr) >= 99)  & (np.mean(arr) <= 101))
check_std = ((np.std(arr) >= 14)  & (np.std(arr) <= 16))

print(check_mean)
print(check_std)

# EXERCISE 4
# Generate 100 random steps, where each step is either -1 or +1.
# Calculate the cumulative position after each step.
# Print the final position, maximum position, and minimum position.
#
# Then generate 5 independent random walks, each containing 100 steps.
# Calculate the cumulative positions for all 5 walks.
# Print the resulting array.

steps = np.random.choice([-1, 1], 100)
print(steps)

steps_cumsum = np.cumsum(steps)
print(steps_cumsum)

print(steps_cumsum[-1])
print(np.max(steps_cumsum))
print(np.min(steps_cumsum))

steps1 = np.random.choice([-1, 1], 100)
steps2 = np.random.choice([-1, 1], 100)
steps3 = np.random.choice([-1, 1], 100)
steps4 = np.random.choice([-1, 1], 100)
steps5 = np.random.choice([-1, 1], 100)
print(steps1, np.cumsum(steps1))
print(steps2, np.cumsum(steps2))
print(steps3, np.cumsum(steps3))
print(steps4, np.cumsum(steps4))
print(steps5, np.cumsum(steps5))

# EXERCISE 5
# Simulate rolling two six-sided dice 100,000 times.
# Calculate the sum of the two dice for every simulation.
# Estimate the probability of getting a sum greater than or equal to 10.
# Print the estimated probability as a percentage.

number_of_sim = 100_000

dice1 = np.random.randint(1, 7, number_of_sim)
dice2 = np.random.randint(1, 7, number_of_sim)

total = dice1 + dice2

probability = np.mean(total >= 10)
print(probability*100)


# ==========================================
# Exercise 6
# ==========================================

# Instructions:
# 1. Create two NumPy arrays:
#    arr1 = [1, 2, 3, 4, 5, 6]
#    arr2 = [4, 5, 6, 7, 8, 9]
# 2. Find the union of both arrays.
# 3. Find the intersection of both arrays.
# 4. Find the difference between arr1 and arr2.
# 5. Find the symmetric difference between both arrays.

arr1 = np.array([1, 2, 3, 4, 5, 6])
arr2 = np.array([4, 5, 6, 7, 8, 9])

print(np.union1d(arr1, arr2))
print(np.intersect1d(arr1, arr2))
print(np.setdiff1d(arr1, arr2))
print(np.setxor1d(arr1, arr2))

# ==========================================
# Exercise 7
# ==========================================

# Instructions:
# 1. Set the random seed to 42.
# 2. Generate an array of 30 random integers between 1 and 20.
# 3. Find all unique values in the array.
# 4. Count how many times
#    each unique value appears.
# 5. Find the values that appear more than once.

np.random.seed(42)

arr = np.random.randint(1, 21, 30)
print(arr)

arr_unique, unique_count = np.unique(arr, return_counts=True)

print(arr_unique, unique_count)
print(arr_unique[unique_count>1])

# ==========================================
# Exercise 8
# ==========================================

# Instructions:
# 1. Set the random seed to 123.
# 2. Create an array containing integers from 1 to 100.
# 3. Randomly select 20 unique values without replacement
#    to create sample_a.
# 4. Randomly select another 20 unique values without replacement
#    to create sample_b.
# 5. Find the intersection of both samples.
# 6. Find the union of both samples.
# 7. Find the symmetric difference between both samples.
# 8. Calculate how many values are shared by both samples.

np.random.seed(123)

arr = np.arange(1, 101)
print(arr)

sample_a = np.random.choice(arr, 20, replace=False)
print(sample_a)

sample_b = np.random.choice(arr, 20, replace=False)
print(sample_b)

print(np.intersect1d(sample_a, sample_b))

print(np.union1d(sample_a, sample_b))

print(np.setxor1d(sample_a, sample_b))

print(np.intersect1d(sample_a, sample_b).size)

# ==========================================
# Exercise 9
# ==========================================

# Instructions:
# Imagine you have two groups of randomly selected customers.

# 1. Set the random seed to 42.
# 2. Create an array containing customer IDs from 1001 to 1200.
# 3. Randomly select 50 unique customers for group_a.
# 4. Randomly select 60 unique customers for group_b.
# 5. Find customers who belong to both groups.
# 6. Find customers who belong only to group_a.
# 7. Find customers who belong only to group_b.
# 8. Find all unique customers belonging to either group.
# 9. Calculate the number of customers in each resulting group.


np.random.seed(42)

customer_id = np.arange(1001, 1201)

group_a = np.random.choice(customer_id, 50, replace=False)
print(group_a)

group_b = np.random.choice(customer_id, 60, replace=False)
print(group_b)

print(np.intersect1d(group_a, group_b))
print(len(np.intersect1d(group_a, group_b)))

print(np.setdiff1d(group_a, group_b))
print(len(np.setdiff1d(group_a, group_b)))

print(np.setdiff1d(group_b, group_a))
print(len(np.setdiff1d(group_b, group_a)))

print(np.union1d(group_a, group_b))
print(len(np.union1d(group_a, group_b)))


# ==========================================
# Exercise 10
# ==========================================

# Instructions:
# Imagine two independent marketing campaigns targeting customers.

# 1. Set the random seed to 2026.
# 2. Create an array of 10,000 customer IDs (from 1 to 10,000).
# 3. Randomly select 1,000 unique customers for campaign_a.
# 4. Randomly select 1,200 unique customers for campaign_b.
# 5. Find the intersection of both campaigns.
# 6. Calculate the number and percentage of customers
#    reached by both campaigns, relative to all 10,000 customers.
# 7. Find the union of both campaigns.
# 8. Calculate the percentage of all customers reached
#    by at least one campaign.
# 9. Find the symmetric difference between both campaigns.
# 10. Verify that the size of the union equals:
#     len(campaign_a) + len(campaign_b) - len(intersection).

np.random.seed(2026)

customer_id = np.arange(1, 10_001)
print(customer_id)

campaign_a = np.random.choice(customer_id, 1_000, replace=False)
print(campaign_a)

campaign_b = np.random.choice(customer_id, 1_200, replace=False)
print(campaign_b)

print(np.intersect1d(campaign_a, campaign_b))
print(np.intersect1d(campaign_a, campaign_b).size, np.intersect1d(campaign_a, campaign_b).size/customer_id.size*100)

print(np.union1d(campaign_a, campaign_b))
print(np.union1d(campaign_a, campaign_b).size/customer_id.size*100)

print(np.setxor1d(campaign_a, campaign_b))

verif = np.union1d(campaign_a, campaign_b).size == len(campaign_a) + len(campaign_b) - len(np.intersect1d(campaign_a, campaign_b))
print(verif)