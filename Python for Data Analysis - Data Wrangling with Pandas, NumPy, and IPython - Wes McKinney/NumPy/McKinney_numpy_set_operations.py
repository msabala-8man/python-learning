import numpy as np

# ==========================================
# Exercise 1
# ==========================================

group_a = np.array([101, 102, 103, 104, 105, 106])
group_b = np.array([104, 105, 106, 107, 108, 109])

# 1. Find the IDs that appear in both groups.
# 2. Find all unique IDs across both groups.
# 3. Count how many unique IDs there are in total.

arr_inter = np.intersect1d(group_a, group_b)
print(arr_inter)

arr_union = np.union1d(group_a, group_b)
print(arr_union)

print(len(arr_union))

# ==========================================
# Exercise 2
# ==========================================

customers = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
buyers = np.array([2, 4, 5, 8, 10])
newsletter_subscribers = np.array([1, 2, 4, 6, 8])

# 1. Find customers who are both buyers and newsletter subscribers.
# 2. Find all customers who are either buyers or newsletter subscribers.
# 3. Use np.isin() to create a Boolean mask identifying customers
#    who are buyers.
# 4. Use the mask to extract those customers from the customers array.

arr_inter = np.intersect1d(buyers, newsletter_subscribers)
print(arr_inter)

arr_union = np.union1d(buyers, newsletter_subscribers)
print(arr_union)

mask = np.isin(customers, buyers)
print(mask)
print(customers[mask])

# ==========================================
# Exercise 3
# ==========================================

registered = np.array([101, 102, 103, 104, 105, 106, 107, 108])
active = np.array([102, 104, 106, 108, 110])

# 1. Find registered customers who are not active.
# 2. Find active customers who are not in the registered group.
# 3. Find customers who appear in both groups.
# 4. Calculate how many registered customers are not active.

arr_diff = np.setdiff1d(registered, active)
print(arr_diff)

arr_dif2 = np.setdiff1d(active, registered)
print(arr_dif2)

arr_inter = np.intersect1d(registered, active)
print(arr_inter)

print(arr_diff.size)

# ==========================================
# Exercise 4
# ==========================================

campaign_a = np.array([11, 12, 13, 14, 15, 16, 17])
campaign_b = np.array([15, 16, 17, 18, 19, 20])
campaign_c = np.array([12, 15, 18, 21])

# 1. Find customers who participated in both campaign A and campaign B.
# 2. Find all unique customers who participated in at least one campaign.
# 3. Find customers who participated in campaign A but not campaign C.
# 4. Identify which customers from campaign A
#    also participated in campaign C.

arr_inter = np.intersect1d(campaign_a, campaign_b)
print(arr_inter)

arr_union = np.union1d(np.union1d(campaign_a, campaign_b), campaign_c)
print(arr_union)

arr_diff = np.setdiff1d(campaign_a, campaign_c)
print(arr_diff)

arr_isin = campaign_a[np.isin(campaign_a, campaign_c)]
print(arr_isin)

# ==========================================
# Exercise 5
# ==========================================

database_old = np.array([201, 202, 203, 204, 205, 206, 207, 208])
database_new = np.array([203, 204, 205, 209, 210, 211])
purchases = np.array([202, 203, 205, 207, 209, 211])

# 1. Find customers present in both database versions.
# 2. Find all unique customers across both database versions.
# 3. Find customers who were removed from the new database.
# 4. Find customers who were added to the new database.
# 5. Find customers who made a purchase and are present in the new database.
# 6. Find customers who appear in exactly one database version.

arr_inter = np.intersect1d(database_old, database_new)
print(arr_inter)

arr_union = np.union1d(database_old, database_new)
print(arr_union)

arr_diff = np.setdiff1d(database_old, database_new)
print(arr_diff)

arr_diff2 = np.setdiff1d(database_new, database_old)
print(arr_diff2)

arr_inter2 = np.intersect1d(database_new, purchases)
print(arr_inter2)

arr_set = np.setxor1d(database_old, database_new)
print(arr_set)