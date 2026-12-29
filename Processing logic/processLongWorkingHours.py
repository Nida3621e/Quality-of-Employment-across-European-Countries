import pandas as pd
import numpy as np

df = pd.read_excel("Raw data/QOE_LongHoursByYears.xlsx", 
                   skiprows=11,
                   skipfooter=7,
                   engine="openpyxl")

#Remove row with GEO(Labels) - finds rows where literal is not equal to GEO(Labels) and keeps those rows 
df = df[df["TIME"] != "GEO (Labels)"]
df = df.reset_index(drop=True)

#Rename Time column to correctly represent countries now
df=df.rename(columns={df.columns[0]:"Country"})

#Checking data types for columns
print(df.dtypes)

# Identify year columns only
year_cols = df.columns[df.columns.astype(str).str.isdigit()]

# Replace : with NaN and convert year columns to numeric
df[year_cols] = df[year_cols].replace(':', np.nan).apply(
    pd.to_numeric, errors='coerce'
)

# Replace missing values with column means (Data completness)
df[year_cols] = df[year_cols].fillna(
    df[year_cols].mean().round(2)
)

#Check for duplicates (uniqueness)
key_dupes = df.duplicated(subset=["Country"]).sum()
print("Duplicate (Countries):", key_dupes)

# True/False: whether any column header appears more than once
has_dupe_cols = df.columns.duplicated().any()
print("Duplicate (Columns):", has_dupe_cols)

# check for invalid entries (Validity)
numeric_df = df.select_dtypes(include='number')

# Check if any negative values exist
print((numeric_df < 0).any().any())

# check for consistent values (Check if any value > 100 exists)(Data consistency)
print((numeric_df > 100).any().any())

# Combine year values with their corresponding Unnamed flag columns
cols = list(df.columns)

for i, col in enumerate(cols):
    if str(col).isdigit() and i + 1 < len(cols):
        next_col = cols[i + 1]

        if str(next_col).startswith("Unnamed"):
            df[col] = (
                df[col].fillna("").astype(str) +
                df[next_col].fillna("").astype(str)
            )

            df.drop(columns=next_col, inplace=True)

# Melt into long format
df_long = df.melt(
    id_vars='Country',
    var_name='Year',
    value_name='Raw'
)

df_long['Year'] = df_long['Year'].astype(int)

# Extract numeric value and flag
extracted = df_long['Raw'].astype(str).str.extract(
    r'^\s*([-+]?\d*\.?\d+)\s*([a-zA-Z]*)\s*$'
)

df_long['Value'] = pd.to_numeric(extracted[0], errors='coerce')
df_long['Flag'] = extracted[1].fillna('')

#Flag rows with aggregated data

geo_col = df.columns[0]
df_long[geo_col] = df_long[geo_col].fillna("").str.strip()
df_long["is_aggregate"] = df_long[geo_col].str.startswith(("European Union", "Euro area"), na=False)

# Identify u flags and flag those rows
has_u_flag = df_long['Flag'].str.contains('u', case=False, na=False)

df_long['unreliable_record'] = has_u_flag

df_long.to_csv("Cleaned data/QOE_LongHoursByYears_cleaned.csv", index=False)