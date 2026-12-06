"""
Synthetic customer survey dataset for NumPy integrated project 1.
100 respondents. All categorical variables are numerically coded.
Missing values:
- satisfaction: np.nan
- monthly_spend: np.nan
- nps: -1
"""

import numpy as np

respondent_id = np.array([
    1001, 1002, 1003, 1004, 1005, 1006, 1007, 1008, 1009, 1010,
    1011, 1012, 1013, 1014, 1015, 1016, 1017, 1018, 1019, 1020,
    1021, 1022, 1023, 1024, 1025, 1026, 1027, 1028, 1029, 1030,
    1031, 1032, 1033, 1034, 1035, 1036, 1037, 1038, 1039, 1040,
    1041, 1042, 1043, 1044, 1045, 1046, 1047, 1048, 1049, 1050,
    1051, 1052, 1053, 1054, 1055, 1056, 1057, 1058, 1059, 1060,
    1061, 1062, 1063, 1064, 1065, 1066, 1067, 1068, 1069, 1070,
    1071, 1072, 1073, 1074, 1075, 1076, 1077, 1078, 1079, 1080,
    1081, 1082, 1083, 1084, 1085, 1086, 1087, 1088, 1089, 1090,
    1091, 1092, 1093, 1094, 1095, 1096, 1097, 1098, 1099, 1100,
])

age = np.array([
    64, 58, 55, 46, 48, 26, 39, 35, 29, 43,
    49, 19, 26, 19, 36, 62, 53, 42, 40, 50,
    64, 42, 38, 31, 55, 37, 37, 29, 45, 53,
    62, 41, 21, 19, 42, 50, 42, 22, 29, 63,
    42, 19, 59, 35, 42, 56, 47, 44, 47, 63,
    64, 22, 28, 59, 60, 21, 38, 27, 32, 60,
    35, 63, 46, 30, 18, 59, 22, 57, 51, 43,
    31, 42, 26, 39, 62, 30, 27, 64, 47, 34,
    45, 31, 49, 26, 25, 51, 44, 52, 28, 54,
    39, 30, 19, 46, 58, 22, 24, 56, 64, 59,
])

gender_code = np.array([
    1, 2, 2, 1, 2, 2, 1, 2, 2, 2,
    2, 1, 1, 2, 1, 1, 1, 2, 2, 2,
    1, 1, 1, 2, 2, 1, 1, 1, 1, 1,
    2, 1, 3, 1, 1, 1, 1, 1, 2, 1,
    1, 1, 1, 1, 2, 2, 2, 1, 1, 3,
    1, 2, 2, 1, 1, 2, 2, 1, 1, 1,
    2, 1, 2, 1, 1, 1, 1, 2, 3, 2,
    1, 2, 2, 2, 1, 1, 2, 2, 2, 1,
    2, 2, 1, 1, 2, 1, 1, 2, 2, 2,
    2, 1, 2, 1, 2, 1, 1, 1, 2, 1,
])

region_code = np.array([
    1, 4, 4, 4, 4, 3, 5, 2, 3, 5,
    4, 4, 5, 5, 2, 5, 5, 1, 1, 1,
    5, 1, 1, 3, 3, 3, 1, 1, 1, 1,
    1, 2, 4, 3, 1, 2, 5, 5, 5, 1,
    1, 5, 1, 5, 1, 1, 4, 2, 4, 3,
    3, 3, 2, 5, 1, 5, 2, 1, 4, 1,
    2, 4, 5, 1, 1, 4, 3, 5, 4, 3,
    1, 5, 5, 3, 4, 1, 5, 1, 5, 2,
    3, 1, 2, 4, 3, 3, 5, 1, 4, 1,
    1, 4, 1, 5, 1, 1, 1, 2, 4, 1,
])

channel_code = np.array([
    4, 2, 3, 3, 3, 2, 2, 4, 1, 1,
    2, 1, 2, 3, 2, 1, 1, 1, 1, 3,
    3, 2, 1, 3, 1, 1, 1, 1, 4, 3,
    4, 2, 4, 2, 1, 1, 1, 4, 1, 1,
    3, 3, 4, 2, 4, 2, 1, 1, 2, 2,
    1, 1, 3, 2, 1, 2, 4, 2, 3, 2,
    3, 3, 2, 3, 1, 1, 1, 1, 3, 1,
    2, 4, 1, 1, 4, 1, 1, 1, 1, 1,
    1, 2, 1, 1, 1, 1, 3, 2, 2, 2,
    2, 2, 3, 2, 2, 1, 3, 1, 3, 3,
])

satisfaction = np.array([
    3, 4, 3, 4, 3, 4, 1, np.nan, 4, 4,
    4, 3, 5, 3, 3, 3, 3, 5, 3, 2,
    4, 2, 3, 2, 1, 5, 3, 3, np.nan, 2,
    4, 3, 4, 2, 5, 4, 4, 5, 4, 3,
    1, 2, 4, 3, 3, 5, 4, 3, 4, 4,
    4, 4, 3, 4, 4, 4, 3, 1, 4, 4,
    2, 4, 4, 4, 4, 4, 4, 2, 3, 3,
    5, 4, 5, np.nan, 5, 4, 4, 4, 3, 3,
    3, 2, 5, 3, 3, 4, 2, 3, 3, 3,
    3, 3, 3, 4, 2, 3, 3, 3, 2, 4,
])

nps = np.array([
    7, 9, 8, 5, 5, 8, 3, 5, 10, 8,
    6, 6, 6, 4, 2, 6, 8, 6, 7, 4,
    10, 7, 4, 0, 4, 10, 4, 4, 10, 7,
    7, 6, 2, 4, 9, 9, 9, 10, 8, 6,
    7, -1, 8, 2, 2, 7, 6, 10, 10, 8,
    7, 7, 7, 7, 4, 6, 8, 1, 8, 7,
    6, 9, 7, 10, 7, 7, 8, 2, 6, 3,
    5, 9, 8, 5, 10, 10, 7, 5, 8, 4,
    9, 4, 10, 3, 5, 8, 4, 7, -1, 5,
    8, 9, 4, 10, 1, 0, 6, 6, 0, 10,
])

monthly_spend = np.array([
    292, 321, 239, 234, 210, 169, 184, 269, 153, 211,
    274, 199, 188, 287, 259, 291, np.nan, 271, 251, 264,
    288, 205, 126, 226, 131, 255, 167, 134, 203, 223,
    278, 148, 299, 66, 227, 211, 235, 227, 265, 386,
    267, 175, 283, 214, 186, 293, 261, 265, 271, 352,
    209, 285, 129, 310, np.nan, 197, 208, 158, 240, 293,
    180, 360, 249, 280, 132, 268, 187, 290, 238, 184,
    222, 232, 277, 173, 258, 241, 223, 293, 269, 189,
    227, 183, 301, 280, 174, 242, 161, 250, 186, 222,
    152, 185, 189, 155, 248, 200, 138, 202, 239, 232,
])

visits_last_month = np.array([
    3, 4, 4, 2, 7, 3, 2, 3, 2, 6,
    3, 5, 2, 3, 3, 2, 3, 5, 1, 1,
    1, 4, 2, 0, 5, 2, 1, 1, 7, 2,
    4, 2, 1, 1, 3, 3, 5, 3, 3, 5,
    3, 1, 5, 2, 1, 1, 5, 1, 3, 6,
    0, 3, 1, 2, 0, 1, 2, 3, 2, 1,
    4, 3, 2, 7, 2, 3, 2, 2, 0, 5,
    4, 3, 6, 0, 4, 2, 3, 3, 3, 3,
    3, 3, 2, 2, 3, 5, 3, 2, 2, 1,
    3, 2, 1, 4, 2, 5, 3, 1, 3, 3,
])

# Codebook
# gender_code: 1 = woman, 2 = man, 3 = non-binary / other
# region_code: 1 = Central, 2 = North, 3 = South, 4 = East, 5 = West
# channel_code: 1 = website, 2 = mobile app, 3 = phone, 4 = physical store
# satisfaction: 1 = very dissatisfied ... 5 = very satisfied; np.nan = missing
# nps: 0-10 scale; -1 = missing
# monthly_spend: monthly spend in PLN; np.nan = missing
# visits_last_month: number of visits in the previous month


# PROJECT 1: CUSTOMER SURVEY DATA ANALYSIS
# Library: NumPy
# Dataset: 100 respondents

# BUSINESS SCENARIO:

# You are a Data Analyst working for a retail company.
# The company has collected survey data from 100 customers
# to better understand customer satisfaction, spending
# behaviour, and engagement across different sales channels.

# Your task is to perform an exploratory data analysis (EDA)
# using NumPy and prepare a concise analytical summary.

# ===========================================================
# EXERCISE 1 - DATA QUALITY AUDIT
# ===========================================================

# 1. Display the shape and data type of every array.
# 2. Check whether all arrays contain the same number
#    of observations.
# 3. Count missing values in satisfaction and monthly_spend.
# 4. Count missing NPS responses (-1).
# 5. Display the minimum, maximum and mean age.
# 6. Check whether there are any duplicate respondent IDs.
# 7. Verify that satisfaction scores are within the valid
#    range (1-5), excluding missing values.

print(respondent_id.shape, respondent_id.dtype)
print(age.shape, age.dtype)
print(gender_code.shape, gender_code.dtype)
print(region_code.shape, region_code.dtype)
print(channel_code.shape, channel_code.dtype)
print(satisfaction.shape, satisfaction.dtype)
print(nps.shape, nps.dtype)
print(monthly_spend.shape, monthly_spend.dtype)
print(visits_last_month.shape, visits_last_month.dtype)

num_of_obs_check = respondent_id.size == age.size == gender_code.size ==  region_code.size == channel_code.size == satisfaction.size == nps.size == monthly_spend.size == visits_last_month.size
print(num_of_obs_check)

satis_missval_count = np.sum(np.isnan(satisfaction))
monthspend_missval_count = np.sum(np.isnan(monthly_spend))
print(satis_missval_count)
print(monthspend_missval_count)

nps_missval = np.sum(nps == -1)
print(nps_missval)

print(np.min(age), np.max(age), np.mean(age))

unique_id = np.unique(respondent_id)
print(unique_id.size == respondent_id.size)

satisf_nanmin = np.nanmin(satisfaction)
satisf_nanmax = np.nanmax(satisfaction)
satisf_range_check = ((satisf_nanmin >= 1) & (satisf_nanmin <= 5) & (satisf_nanmax <= 5) and (satisf_nanmax >= 1))
print(satisf_range_check)

# ===========================================================
# EXERCISE 2 - DEMOGRAPHIC ANALYSIS
# ===========================================================

# 1. Calculate the number of respondents in each
#    gender category.
# 2. Calculate the percentage distribution of gender.
# 3. Calculate the number of respondents in each region.
# 4. Calculate the mean, median, minimum and maximum age.
# 5. Divide respondents into three age groups:
#    - Young: 18-29
#    - Middle-aged: 30-49
#    - Senior: 50+
# 6. Count respondents in each age group.
# 7. Identify the age group with the highest number
#    of respondents.

gender_unique, gender_cat_count = np.unique(gender_code, return_counts=True)
print(gender_unique, gender_cat_count)

women = gender_cat_count[0]
men = gender_cat_count[1]
non_binary = gender_cat_count[-1]
print(women)
print(men)
print(non_binary)

women_perc = women/respondent_id.size*100
men_perc = men/respondent_id.size*100
non_binary_perc = non_binary/respondent_id.size*100
print(women_perc)
print(men_perc)
print(non_binary_perc)

region_unique, region_count = np.unique(region_code, return_counts=True)
print(region_unique, region_count)

print(np.mean(age), np.median(age), np.min(age), np.max(age))

young = respondent_id[((age >= 18) & (age <= 29))]
midd_age = respondent_id[((age >= 30) & (age <= 49))]
senior = respondent_id[((age >= 50))]
print(young, young.size)
print(midd_age, midd_age.size)
print(senior, senior.size)

age_groups = np.array(["Young", "Middle-aged", "Senior"])
age_counts = np.array([young.size, midd_age.size, senior.size])

highest_group = age_groups[np.argmax(age_counts)]

print(highest_group)

# Business question:
# What does the demographic structure of your sample
# look like?

# Women slightly outnumber men in the sample.
# The age groups have a relatively balanced distribution.
# Further population data would be needed to assess
# whether the sample is representative.

# ===========================================================
# EXERCISE 3 - CUSTOMER SATISFACTION ANALYSIS
# ===========================================================

# 1. Calculate the mean satisfaction score,
#    excluding missing values.
# 2. Calculate the median satisfaction score.
# 3. Count how many respondents selected each
#    satisfaction score (1-5).
# 4. Calculate the percentage distribution of
#    satisfaction scores.
# 5. Identify the most common satisfaction score.
# 6. Calculate the percentage of satisfied customers
#    (scores 4 or 5).
# 7. Identify respondents with low satisfaction
#    (scores 1 or 2).
# 8. Create a new array containing only valid
#    satisfaction scores.

# Business question:
# How satisfied are the company's customers overall?

print(np.nanmean(satisfaction))

print(np.nanmedian(satisfaction))

valid_satisf = satisfaction[~np.isnan(satisfaction)]

satisf_unique_score, satisf_score_count = np.unique(valid_satisf, return_counts=True)

satisf_perc = satisf_score_count / valid_satisf.size * 100
print(satisf_perc)

print(satisf_unique_score[np.argmax(satisf_score_count)])

satisfied_cust_perc = (satisfaction[satisfaction > 3]).size/valid_satisf.size*100
print(satisfied_cust_perc)

low_satisf_resp = respondent_id[satisfaction < 3]
print(low_satisf_resp)

# The average satisfaction score indicates a moderate
# level of customer satisfaction.
# Almost half of the respondents are satisfied
# (scores 4 or 5).
# The distribution of satisfaction scores provides
# additional insight into customer sentiment.

# ===========================================================
# EXERCISE 4 - NPS ANALYSIS
# ===========================================================

# 1. Exclude missing NPS responses (-1).
# 2. Calculate the average NPS response.
# 3. Count Promoters (scores 9-10).
# 4. Count Passives (scores 7-8).
# 5. Count Detractors (scores 0-6).
# 6. Calculate the percentage of each group.
# 7. Calculate the Net Promoter Score:

#    NPS = %Promoters - %Detractors

# 8. Identify whether the resulting NPS is positive
#    or negative.

# Business question:
# How likely are customers to recommend the company?

nps_valid = nps[nps != -1]
print(nps_valid, nps_valid.size)

print(np.mean(nps_valid))

promoters_count = (nps_valid[nps_valid > 8]).size
print(promoters_count)
promoters_perc = promoters_count / nps_valid.size * 100
print(promoters_perc)

passives_count = (nps_valid[(nps_valid == 7) | (nps_valid == 8)]).size
print(passives_count)
passives_perc = passives_count / nps_valid.size * 100
print(passives_perc)

detractors_count = (nps_valid[nps_valid < 7]).size
print(detractors_count)
detractors_perc = detractors_count / nps_valid.size * 100
print(detractors_perc)

net_promoter_score = promoters_perc - detractors_perc
print(net_promoter_score)

if net_promoter_score > 0:
    print('Net promoter score is positive.')
elif net_promoter_score == 0:
    print('Net promoter score is equal to 0.')
else:
    print('Net promoter score is negative.')

# Nearly 1 out of 5 customers is likely to promote the company.

# ===========================================================
# EXERCISE 5 - SPENDING BEHAVIOUR
# ===========================================================

# 1. Calculate the mean monthly spending,
#    excluding missing values.
# 2. Calculate the median monthly spending.
# 3. Calculate the standard deviation.
# 4. Identify the minimum and maximum monthly spending.
# 5. Identify respondents who spend more than the average.
# 6. Count respondents who spend more than 200 PLN.
# 7. Calculate the total monthly spending represented
#    by the available observations.
# 8. Sort respondents by monthly spending in descending
#    order and identify the five highest spenders.

# Business question:
# What does customer spending behaviour look like?

print(np.nanmean(monthly_spend))

print(np.nanmedian(monthly_spend))

print(np.nanstd(monthly_spend))

print(np.nanmin(monthly_spend), np.nanmax(monthly_spend))

monthly_spend_valid = monthly_spend[~np.isnan(monthly_spend)]
print(monthly_spend_valid, monthly_spend_valid.size)
monthly_spend_valid_resp = respondent_id[~np.isnan(monthly_spend)]
print(monthly_spend_valid_resp, monthly_spend_valid_resp.size)

###punkty 5, 6, 7 można zrobić po prostu filtrując dane, filtrowanie z nan zwraca false, więc zostanie pominięte

more_than_avg_spend = monthly_spend_valid_resp[monthly_spend_valid > np.nanmean(monthly_spend)]
print(more_than_avg_spend)

print((monthly_spend_valid_resp[monthly_spend_valid > 200]).size)

print(np.nansum(monthly_spend_valid))

monthly_spend_valid_resp_sort_arg = np.argsort(monthly_spend_valid)[::-1]
print(monthly_spend_valid[monthly_spend_valid_resp_sort_arg][:5])
print(monthly_spend_valid_resp[monthly_spend_valid_resp_sort_arg][:5])

# 2 out of 3 customers are spending more than 200 pln.

# ===========================================================
# EXERCISE 6 - SALES CHANNEL ANALYSIS
# ===========================================================

# 1. Count respondents in each sales channel.
# 2. Calculate the percentage distribution of sales
#    channels.
# 3. Calculate average satisfaction for each channel.
# 4. Calculate average monthly spending for each channel,
#    excluding missing values.
# 5. Identify the channel with the highest average
#    satisfaction.
# 6. Identify the channel with the highest average
#    monthly spending.
# 7. Identify the channel with the highest number
#    of respondents.
# 8. Compare the results across all four channels.

# Business question:
# Which sales channel performs best in terms of
# customer satisfaction and spending?

channel_unique, channel_count = np.unique(channel_code, return_counts=True)
print(channel_unique, channel_count)

channel_1_perc = channel_count[0]/channel_code.size*100
channel_2_perc = channel_count[1]/channel_code.size*100
channel_3_perc = channel_count[2]/channel_code.size*100
channel_4_perc = channel_count[3]/channel_code.size*100
print(channel_1_perc, channel_2_perc, channel_3_perc, channel_4_perc)

channel_1_mean_satisf = np.nanmean(satisfaction[channel_code == 1])
channel_2_mean_satisf = np.nanmean(satisfaction[channel_code == 2])
channel_3_mean_satisf = np.nanmean(satisfaction[channel_code == 3])
channel_4_mean_satisf = np.nanmean(satisfaction[channel_code == 4])
print(channel_1_mean_satisf, channel_2_mean_satisf, channel_3_mean_satisf, channel_4_mean_satisf)

channel_1_mean_spend = np.nanmean(monthly_spend[channel_code == 1])
channel_2_mean_spend = np.nanmean(monthly_spend[channel_code == 2])
channel_3_mean_spend = np.nanmean(monthly_spend[channel_code == 3])
channel_4_mean_spend = np.nanmean(monthly_spend[channel_code == 4])
print(channel_1_mean_spend, channel_2_mean_spend, channel_3_mean_spend, channel_4_mean_spend)

print('The highest average satisfaction channel:', channel_unique[np.nanargmax([channel_1_mean_satisf, channel_2_mean_satisf, channel_3_mean_satisf, channel_4_mean_satisf])], 
      np.nanmax([channel_1_mean_satisf, channel_2_mean_satisf, channel_3_mean_satisf, channel_4_mean_satisf]))

print('The highest average monthly spending channel:', channel_unique[np.nanargmax([channel_1_mean_spend, channel_2_mean_spend, channel_3_mean_spend, channel_4_mean_spend])], 
      np.nanmax([channel_1_mean_spend, channel_2_mean_spend, channel_3_mean_spend, channel_4_mean_spend]))

print('The highest number of respondents channel:', channel_unique[np.nanargmax(channel_count)], np.nanmax(channel_count))

# The analysis shows that customers using Channel 4 are desrcibing the highest average level of satisfaction.
# They are also spending the highest amount of money. 
# It is important to notice that Channel 4 customers number is the lowest, so it requiers further analysis.  


# ===========================================================
# EXERCISE 7 - CUSTOMER SEGMENTATION
# ===========================================================

# Create customer segments based on the following criteria:

# - High satisfaction: satisfaction score 4 or 5.
# - Low satisfaction: satisfaction score 1 or 2.
# - High spending: monthly spending above 200 PLN.
# - Low spending: monthly spending below or equal to
#   200 PLN.

# Then:

# 1. Count customers in each segment.
# 2. Identify customers with both high satisfaction
#    and high spending.
# 3. Identify customers with low satisfaction
#    and high spending.
# 4. Identify customers with high satisfaction
#    but low spending.
# 5. Calculate the average age of customers in each
#    combined segment where valid data is available.
# 6. Identify respondents who do not belong to either
#    the high- or low-satisfaction group, including
#    missing satisfaction.

# Business question:
# Are highly satisfied customers necessarily the
# company's highest spenders?

high_satisf_resp = respondent_id[satisfaction > 3]
print(high_satisf_resp, high_satisf_resp.size)

low_satisf_resp = respondent_id[satisfaction < 3]
print(low_satisf_resp, low_satisf_resp.size)

high_spend_resp = respondent_id[monthly_spend > 200]
print(high_spend_resp, high_spend_resp.size)

low_spend_resp = respondent_id[monthly_spend <= 200]
print(low_spend_resp, low_spend_resp.size)

high_satisf_high_spend_resp = np.intersect1d(high_satisf_resp, high_spend_resp)
print(high_satisf_high_spend_resp, high_satisf_high_spend_resp.size)

high_satisf_high_spend_age = age[np.isin(respondent_id, high_satisf_high_spend_resp)]
print(high_satisf_high_spend_age, high_satisf_high_spend_age.size)
print(np.nanmean(high_satisf_high_spend_age))

low_satisf_high_spend_resp = np.intersect1d(low_satisf_resp, high_spend_resp)
print(low_satisf_high_spend_resp, low_satisf_high_spend_resp.size)

low_satisf_high_spend_age = age[np.isin(respondent_id, low_satisf_high_spend_resp)]
print(low_satisf_high_spend_age, low_satisf_high_spend_age.size)
print(np.nanmean(low_satisf_high_spend_age))

high_satisf_low_spend_resp = np.intersect1d(high_satisf_resp, low_spend_resp)
print(high_satisf_low_spend_resp, high_satisf_low_spend_resp.size)

high_satisf_low_spend_age = age[np.isin(respondent_id, high_satisf_low_spend_resp)]
print(high_satisf_low_spend_age, high_satisf_low_spend_age.size)
print(np.nanmean(high_satisf_low_spend_age))

non_high_low_satisf_resp = np.setdiff1d(np.setdiff1d(respondent_id, low_satisf_resp), high_satisf_resp)
print(non_high_low_satisf_resp, non_high_low_satisf_resp.size)

#The sample includes customers with missing values in satisfaction level and monthly spending, their results were not taken into analysis (analysed sample N=95).
#The analysis shows that approximately 50% of customers desribe high satisfaction level (4, 5).
#In addition approximately 70% of customers belong to high spending group (more than 200 PLN per mounth).
#Moreover, approximately 40% of customers describe high satisfaction level (4, 5) and belong to high spending group (more than 200 PLN per mounth).
#To sum up, the great majority of high satisfaction level customers are high spenders.
 
# ===========================================================
# EXERCISE 8 - REGIONAL PERFORMANCE
# ===========================================================

# 1. Calculate the number of respondents in each region.
# 2. Calculate average satisfaction by region.
# 3. Calculate average monthly spending by region.
# 4. Identify the region with the highest average
#    satisfaction.
# 5. Identify the region with the highest average spending.
# 6. Identify the region with the lowest average
#    satisfaction.
# 7. Compare regional results.
# 8. Sort regions according to average monthly spending.

# Business question:
# Are there meaningful differences in customer behaviour
# across regions?

region_unique, region_count = np.unique(region_code, return_counts=True)
print(region_unique, region_count)

reg_1_satisf_mean = np.nanmean(satisfaction[region_code==1])
reg_2_satisf_mean = np.nanmean(satisfaction[region_code==2])
reg_3_satisf_mean = np.nanmean(satisfaction[region_code==3])
reg_4_satisf_mean = np.nanmean(satisfaction[region_code==4])
reg_5_satisf_mean = np.nanmean(satisfaction[region_code==5])
reg_satisf_mean = [reg_1_satisf_mean, reg_2_satisf_mean, reg_3_satisf_mean, reg_4_satisf_mean, reg_5_satisf_mean]
print(reg_satisf_mean)

reg_1_spend_mean = np.nanmean(monthly_spend[region_code==1])
reg_2_spend_mean = np.nanmean(monthly_spend[region_code==2])
reg_3_spend_mean = np.nanmean(monthly_spend[region_code==3])
reg_4_spend_mean = np.nanmean(monthly_spend[region_code==4])
reg_5_spend_mean = np.nanmean(monthly_spend[region_code==5])
reg_spend_mean = [reg_1_spend_mean, reg_2_spend_mean, reg_3_spend_mean, reg_4_spend_mean, reg_5_spend_mean]
print(reg_spend_mean)

print('Highest avereage satisfaction region:', region_unique[np.argmax(reg_satisf_mean)])
print('Highest average spending region:', region_unique[np.argmax(reg_spend_mean)])
print('Lowest average satisfaction region:', region_unique[np.argmin(reg_satisf_mean)])
print('Regions sorted according to average monthly spending:', region_unique[np.argsort(reg_spend_mean)[-1::-1]], np.sort(reg_spend_mean)[-1::-1])

#First of all, regions are different in terms of the number of customers, the highest number region is region 1, and the lowest number is region 2
#(which is almost 3 times smaller). It is important to take this into consideration.
#All regions average level of satisfacton is slightly more positive and the difference
#  across all regions is rather small (the lowest region 2 = 3.2 and the highest region 4 ~ 3.55).
#All regions average level of monthly spending is slightly above 200 PLN, the highest region 4 is almost 1.25% times higher then the lowest region 3.
#Moreover, the highest average level of satisfaction and the highest average monthly spend is region 4, 
# which may be described as balanced in terms of the number of customers.
# The data requier further analysis to determin the reasons behind these results.    

# ===========================================================
# EXERCISE 9 - CUSTOMER DATA INTEGRATION
# ===========================================================

# 1. Create a new 2D array containing the following
#    variables in this order:
#    - respondent ID
#    - age
#    - gender code
#    - region code
#    - channel code
#    - satisfaction
#    - NPS
#    - monthly spending
#    - number of visits

# 2. Check the dimensions of the resulting array.
# 3. Extract the first 10 respondents.
# 4. Extract all respondents aged 40 or older.
# 5. Extract respondents who visited the company
#    at least 3 times last month.
# 6. Create a separate array containing only respondents
#    with valid satisfaction and monthly spending values.
# 7. Sort this array by monthly spending in descending
#    order.
# 8. Identify the 10 respondents with the highest
#    monthly spending.

# Important:
# Preserve the original respondent IDs when extracting
# and sorting records.

np.set_printoptions(suppress=True)

print(respondent_id.shape)
print(age.shape)

respondent_id_2d = np.vstack(respondent_id)
print(respondent_id_2d.shape)

age_2d = np.vstack(age)
print(age_2d.shape)

arr_2d = np.concatenate((np.vstack(respondent_id), np.vstack(age), np.vstack(gender_code), np.vstack(region_code), 
                           np.vstack(channel_code), np.vstack(satisfaction), np.vstack(nps), np.vstack(monthly_spend), 
                           np.vstack(visits_last_month)), axis=1)

########prościej zrobić array_2d przez np.column_stack

print(arr_2d)
print(arr_2d.shape, arr_2d.dtype, arr_2d.ndim)

first_10_resp = arr_2d[:10, :]
print(first_10_resp, first_10_resp.shape)

age_40_or_older = arr_2d[arr_2d[:, 1] >= 40]
print(age_40_or_older, age_40_or_older.shape)

visits_3_or_more = arr_2d[arr_2d[:, 8] >= 3]
print(visits_3_or_more, visits_3_or_more.shape)

valid_satisf_and_spending = arr_2d[~np.isnan(arr_2d[:, 5]) & ~np.isnan(arr_2d[:, 7])]
print(valid_satisf_and_spending, valid_satisf_and_spending.shape)

monthly_spend_desc_arg = np.argsort(valid_satisf_and_spending[:, 7])[::-1]
print(monthly_spend_desc_arg)

monthly_spend_desc = valid_satisf_and_spending[monthly_spend_desc_arg]
print(monthly_spend_desc, monthly_spend_desc.shape)

print(monthly_spend_desc[:10, :], (monthly_spend_desc[:10, :]).shape)

# ===========================================================
# EXERCISE 10 - FINAL ANALYTICAL SUMMARY
# ===========================================================

# Prepare a final analytical summary using the results
# from Exercises 1-9.

# Your summary should include:

# 1. Total number of respondents and overall data quality.
# 2. Main demographic characteristics.
# 3. Overall customer satisfaction.
# 4. NPS result.
# 5. Average customer spending.
# 6. Best-performing sales channel.
# 7. Best-performing region.
# 8. Key differences between customer segments.
# 9. Three interesting findings from the analysis.
# 10. Two business recommendations based on your findings.

# Important:
# Recommendations must be supported by your calculated
# results. Do not make assumptions that cannot be
# justified by the data.

# ===========================================================
# GENERAL RULES
# ===========================================================

# 1. Use NumPy only. Do not use Pandas.
# 2. Use the provided dataset.
# 3. Do not modify the original arrays unless explicitly
#    required.
# 4. Use clear and descriptive variable names.
# 5. Write code comments in English.
# 6. Focus on readable and logically correct solutions.
# 7. Use functions and methods covered in previous lessons.

# PROJECT OBJECTIVE:

# Demonstrate the ability to independently use NumPy
# for a practical data analysis workflow, from data
# quality assessment to business insights.


# 1. Total number of respondents and overall data quality.

#Overall there are 100 customers in the sample. 7% of the respondents have missing values in satisfaction level, nps or monthly spending.

# 2. Main demographic characteristics.

print(women_perc)
print(men_perc)

#There is slightly more women than man.

print(np.mean(age), np.median(age), np.std(age))

#The average age and median age of the sample is approximately 40.

print('Young:', young.size/respondent_id.size*100)
print('Middle-aged:', midd_age.size/respondent_id.size*100)
print('Senior:', senior.size/respondent_id.size*100)

#The biggest number segment is middle-aged.
# The age groups have a relatively balanced distribution.

print(region_unique, region_count/respondent_id.size*100)

#The biggest number region is region 1 and the lowest region 2.

#3. Overall customer satisfaction.

#The average satisfaction score indicates a moderate
#level of customer satisfaction.
#Almost half of the respondents are satisfied
#(scores 4 or 5).

#4. NPS result.

#Nearly 1 out of 5 customers is likely to promote the company.
#Net promoting score is negative. 

# 5. Average customer spending.

# 2 out of 3 customers are spending more than 200 pln.

# 6. Best-performing sales channel.

# The analysis shows that customers using Channel 4 are desrcibing the highest average level of satisfaction.
# They are also spending the highest amount of money. 
# It is important to notice that Channel 4 customers number is the lowest, so it requiers further analysis.

# 7. Best-performing region.

#The sample includes customers with missing values in satisfaction level and monthly spending, their results were not taken into analysis (analysed sample N=95).
#The analysis shows that approximately 50% of customers desribe high satisfaction level (4, 5).
#In addition approximately 70% of customers belong to high spending group (more than 200 PLN per mounth).
#Moreover, approximately 40% of customers describe high satisfaction level (4, 5) and belong to high spending group (more than 200 PLN per mounth).
#To sum up, the great majority of high satisfaction level customers are high spenders.

# 8. Key differences between customer segments.

#First of all, regions are different in terms of the number of customers, the highest number region is region 1, and the lowest number is region 2
#(which is almost 3 times smaller). It is important to take this into consideration.
#All regions average level of satisfacton is slightly more positive and the difference
#  across all regions is rather small (the lowest region 2 = 3.2 and the highest region 4 ~ 3.55).
#All regions average level of monthly spending is slightly above 200 PLN, the highest region 4 is almost 1.25% times higher then the lowest region 3.
#Moreover, the highest average level of satisfaction and the highest average monthly spend is region 4, 
# which may be described as balanced in terms of the number of customers.
# The data requier further analysis to determin the reasons behind these results. 

# 9. Three interesting findings from the analysis.
# 10. Two business recommendations based on your findings.