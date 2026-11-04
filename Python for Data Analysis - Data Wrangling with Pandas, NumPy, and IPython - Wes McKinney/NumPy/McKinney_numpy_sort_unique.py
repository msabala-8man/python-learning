import numpy as np

# Exercise 1
# Create a NumPy array containing:
# [45, 12, 78, 23, 12, 56, 9]
#
# 1. Sort the array in ascending order.
# 2. Sort the array in descending order.
# 3. Print the original array to verify that it remains unchanged.

arr = np.array([45, 12, 78, 23, 12, 56, 9])

array_sort = np.sort(arr)
print(array_sort)

array_sort_desc = np.flip(array_sort)
print(array_sort_desc)

print(arr)

# Exercise 2
# Create the following 2D NumPy array:
# [[34, 12, 56, 23],
#  [78, 45, 11, 67],
#  [29, 88, 14, 52]]
#
# 1. Sort each row in ascending order.
# 2. Sort each column in ascending order.
# 3. Print the results separately.

arr = np.array([[34, 12, 56, 23],
 [78, 45, 11, 67],
 [29, 88, 14, 52]])

arr_row_sort = np.sort(arr, axis=1)
print(arr_row_sort)

arr_col_sort = np.sort(arr, axis=0)
print(arr_col_sort)

# Exercise 3
# Create a NumPy array containing:
# [40, 10, 30, 20, 50]
#
# 1. Return the indices that would sort the array in ascending order.
# 2. Use those indices to create a sorted version of the original array.
# 3. Return the indices that would sort the array in descending order.

arr = np.array([40, 10, 30, 20, 50])

arr_argsort = np.argsort(arr)
print(arr_argsort)
arr_sort = arr[arr_argsort]
print(arr_sort)

arr_argsort_desc = np.argsort(arr)[::-1]
print(arr_argsort_desc)

arr_sort_desc = arr[arr_argsort_desc]
print(arr_sort_desc)

# Exercise 4
# Create a NumPy array containing:
# [4, 2, 7, 2, 4, 9, 7, 2, 5, 9, 4, 4]
#
# 1. Find all unique values in ascending order.
# 2. Find all unique values and the number of times each value occurs.
# 3. Identify the value that occurs most frequently.

arr = np.array([4, 2, 7, 2, 4, 9, 7, 2, 5, 9, 4, 4])

arr_unique, unique_count = np.unique(arr, return_counts=True)
print(arr_unique)
print(unique_count)

argmax_count = np.argmax(unique_count)
print(argmax_count)

most_freq_val = arr_unique[argmax_count]
print(most_freq_val)

# Exercise 5
# Create the following 2D NumPy array:
# [[3, 1, 3, 2, 1],
#  [5, 5, 2, 4, 2],
#  [7, 8, 7, 8, 9]]
#
# 1. Sort each row in ascending order.
# 2. Find the unique values in the entire array and count their occurrences.
# 3. Find the unique values in each row separately.
# 4. Find the unique values in each column separately.

arr = np.array([[3, 1, 3, 2, 1],
[5, 5, 2, 4, 2],
[7, 8, 7, 8, 9]])

rows_sort = np.sort(arr, axis=1)
print(rows_sort)

arr_unique, unique_count = np.unique(arr, return_counts=True)
print(arr_unique)
print(unique_count)

# Unique values in each row
for row in arr: 
    print(np.unique(row))

# Unique values in each column
for col in arr.T:
    print(np.unique(col))


# Exercise 6
# Create a NumPy array representing the number of purchases made by 8 customers:
# [12, 5, 19, 12, 8, 25, 5, 16]
#
# 1. Sort the values in descending order.
# 2. Use argsort() to get the indices that would sort the values in descending order.
# 3. Identify the customer positions (indices) of the 3 highest values.
# 4. Calculate the mean and median of the original array.

arr = np.array([12, 5, 19, 12, 8, 25, 5, 16])
print(arr)

arr_sort_desc = np.sort(arr)[::-1]
print(arr_sort_desc)

arr_argsort_desc = np.argsort(arr)[::-1]
print(arr_argsort_desc)
print(arr[arr_argsort_desc])

print(arr_argsort_desc[:3])

print(np.mean(arr))
print(np.median(arr))

# Exercise 7
# Create a NumPy array representing product categories encoded as numbers:
# [2, 1, 3, 2, 4, 1, 2, 3, 3, 4, 1, 2, 5, 4, 3]
#
# 1. Find all unique categories and their counts.
# 2. Identify the category that appears most frequently.
# 3. Calculate the percentage of observations belonging to each category.
# 4. Sort the categories by frequency in descending order and display
#    the corresponding counts in the same order.

arr = np.array([2, 1, 3, 2, 4, 1, 2, 3, 3, 4, 1, 2, 5, 4, 3])
print(arr)

unique, unique_count = np.unique(arr, return_counts=True)
print(unique, unique_count)

print(unique[np.argmax(unique_count)])

percent = unique_count / np.sum(unique_count) * 100
print(percent)

unique_count_sort = np.argsort(unique_count)[::-1]
print(unique_count_sort)

print(unique[unique_count_sort], unique_count[unique_count_sort])

# Exercise 8
# Create the following NumPy array, where rows represent stores
# and columns represent months:
# [[120, 150, 130, 170],
#  [90, 110, 105, 125],
#  [200, 180, 220, 210],
#  [120, 150, 130, 170]]
#
# 1. Calculate the total sales for each store.
# 2. Calculate the average sales for each month.
# 3. Sort the sales within each store in ascending order.
# 4. Identify the indices of the stores ranked from highest to lowest
#    total sales.
# 5. Find the unique rows in the array.

arr = np.array([[120, 150, 130, 170],
 [90, 110, 105, 125],
 [200, 180, 220, 210],
 [120, 150, 130, 170]])
print(arr)

total_sales = np.sum(arr, axis=1)
print(total_sales)

aver_month_sale = np.mean(arr, axis=0)
print(aver_month_sale)

stores_sort = np.sort(arr, axis=1)
print(stores_sort)

stores_rank = np.argsort(total_sales)[::-1]
print(stores_rank)

print(arr[stores_rank])

unique_rows = np.unique(arr, axis=0)
print(unique_rows)

# Exercise 9
# Create a NumPy array representing response times in seconds:
# [12.5, 15.0, np.nan, 18.5, 11.0, np.nan, 14.0, 20.0, 13.5]
#
# 1. Create a Boolean mask identifying missing values.
# 2. Count the number of missing values.
# 3. Calculate the mean while ignoring missing values.
# 4. Create a new array containing only values greater than 13.0,
#    excluding missing values.
# 5. Sort the valid values in descending order.

arr = np.array([12.5, 15.0, np.nan, 18.5, 11.0, np.nan, 14.0, 20.0, 13.5])
print(arr)

mask = np.isnan(arr)
print(mask)

arr_no_nan = arr[~mask]
print(arr_no_nan)

print(np.sum(mask))
print(np.mean(arr_no_nan))

mask_2 = arr_no_nan > 13
print(mask_2)

arr_2 = arr_no_nan[mask_2]
print(arr_2)

arr_2_sort_desc = np.sort(arr_2)[::-1]
print(arr_2_sort_desc)

# Exercise 10
# Create the following 2D NumPy array, where rows represent employees
# and columns represent quarterly performance scores:
# [[78, 85, 90, 88],
#  [92, 89, 95, 91],
#  [65, 70, 72, 68],
#  [92, 89, 95, 91],
#  [81, np.nan, 84, 87],
#  [74, 79, 77, 82]]
#
# 1. Calculate the average score for each employee, ignoring missing values.
# 2. Identify the indices of employees ranked from highest to lowest average.
# 3. Identify the employees whose average score is at least 80.
# 4. Find the unique employee score profiles, treating each row as a profile.
# 5. Calculate the mean score for each quarter, ignoring missing values.
# 6. Identify the highest score in the entire dataset, ignoring missing values,
#    and determine its row and column indices.
#
# Note: Use NumPy operations. You may use loops if they help you solve the task.

arr = np.array([[78, 85, 90, 88],
 [92, 89, 95, 91],
 [65, 70, 72, 68],
 [92, 89, 95, 91],
 [81, np.nan, 84, 87],
 [74, 79, 77, 82]])



nan_mean = np.nanmean(arr, axis=1)
print(nan_mean)

mean_argsort = np.argsort(nan_mean)[::-1]
print(mean_argsort)
print(nan_mean[mean_argsort])

mask = nan_mean >= 80
print(mask)
print(arr[mask])

unique = np.unique(arr, axis=0)
print(unique)

quarter_nan_mean = np.nanmean(arr, axis=0)
print(quarter_nan_mean)

row_ind, col_ind = np.where(arr==np.nanmax(arr))
print(row_ind, col_ind)








