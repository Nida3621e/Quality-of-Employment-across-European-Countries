import pandas as pd
import numpy as np

df = pd.read_excel("Raw data/QOE_EmployeesWorkingonWeekends.xlsx", 
                   skiprows=11,
                   skipfooter=7,
                   engine="openpyxl")

#Remove row with GEO(Labels)
df = df[df["TIME"] != "GEO (Labels)"]

#Rename Time column to correctly represent Country now
df=df.rename(columns={df.columns[0]:"Country"})

#Flag rows with aggregated data

geo_col = df.columns[0]
df[geo_col] = df[geo_col].fillna("").str.strip()
df["is_aggregate"] = df[geo_col].str.startswith(("European Union", "Euro area"), na=False)

#check for missing values (completeness)
has_colon_missing = df.apply(lambda col: col.astype(str).str.strip().eq(":")).any().any()
print("Missing values?", has_colon_missing)  # True or False

# The year columns are not numbers to perform transformation for missing values, therefore converting them to numbers first

year_cols = df.columns.drop(['Country', 'is_aggregate'])

df[year_cols] = df[year_cols].apply(pd.to_numeric, errors='coerce')

#Replace missing values with means
# Convert numeric-looking string columns if needed (skipping text/flag columns)
df[year_cols] = df[year_cols].fillna(np.round(df[year_cols].mean(),decimals=2))

#Checking data types for columns
print(df.dtypes)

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
cols = list(df.columns)

for i, col in enumerate(cols):
    if str(col).isdigit() and i + 1 < len(cols):
        next_col = cols[i + 1]

        if str(next_col).startswith("Unnamed"):
            print("here")
            if df[col].astype(str).str.contains(r"u", case=False, na=False).any():
                df["unreliable_records"] = True
            else:
                df["unreliable_records"] = False

            df.drop(columns=next_col, inplace=True)

df.to_csv("Cleaned data/QOE_EmployeesWorkingonWeekends_cleaned.csv", index=False)
