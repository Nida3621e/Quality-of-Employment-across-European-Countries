import pandas as pd
import numpy as np

df = pd.read_excel("Raw data/QOE_LongWorkingHoursByGender.xlsx", 
                   skiprows=11,
                   skipfooter=6,
                   engine="openpyxl")

#Remove row with GEO(Labels)
df = df[df["SEX (Labels)"] != "GEO (Labels)"]

#Rename Time column to correctly represent Country now
df=df.rename(columns={df.columns[0]:"Country"})

#Flag rows with aggregated data

geo_col = df.columns[0]
df[geo_col] = df[geo_col].fillna("").str.strip()
df["is_aggregate"] = df[geo_col].str.startswith(("European Union", "Euro area"), na=False)

#check for missing values (completeness)
has_colon_missing = df.apply(lambda col: col.astype(str).str.strip().eq(":")).any().any()
print("Missing values?", has_colon_missing)  # True or False


#Checking data types for columns
print(df.dtypes)

# The gender columns are not numbers to perform transformation for missing values, therefore converting them to numbers first

gender_cols = df.columns[
    df.columns.astype(str).str.contains('Male|Female', case=False, regex=True)
]
df[gender_cols] = df[gender_cols].apply(pd.to_numeric, errors='coerce')

#Replace missing values with means
# Convert numeric-looking string columns if needed (skipping text/flag columns)
df[gender_cols] = df[gender_cols].fillna(np.round(df[gender_cols].mean(),decimals=2))

#Check for duplicates (uniqueness)
key_dupes = df.duplicated(subset=["Country"]).sum()
print("Duplicate (Country):", key_dupes)

# True/False: whether any column header appears more than once
has_dupe_cols = df.columns.duplicated().any()
print("Duplicate (Columns):", has_dupe_cols)

# check for invalid entries (Validity)
numeric_df = df.select_dtypes(include='number')

# Check if any negative values exist
print((numeric_df < 0).any().any())

# check for consistent values (Data consistency)
numeric_df = df.select_dtypes(include='number')

# Check if any value > 100 exists
print((numeric_df > 100).any().any())

#Did not have any missing or duplicate values so no transformation

# Flag unreliable records
# Identify unreliable records using Male and Female flag columns
male_flag = df.columns[
    (df.columns.astype(str).str.startswith("Unnamed"))
][0]

female_flag = df.columns[
    (df.columns.astype(str).str.startswith("Unnamed"))
][1]

df["unreliable_records"] = (
    df[male_flag].astype(str).str.contains("u", case=False, na=False) |
    df[female_flag].astype(str).str.contains("u", case=False, na=False)
)

# Drop both Unnamed flag columns
df.drop(columns=[male_flag, female_flag], inplace=True)

df.to_csv("Cleaned data/QOE_LongWorkingHoursByGender_Cleaned.csv", index=False)
