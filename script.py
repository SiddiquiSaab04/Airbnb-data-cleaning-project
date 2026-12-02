import pandas as pd
import numpy as np

# # Display settings (script ke shuru mein rakhna best hota hai)
pd.set_option("display.max_rows", None)
pd.set_option("display.max_columns", None)
pd.set_option("display.width", 1000)

def extract():
    listings = pd.read_csv("data/raw/listings.csv")
    reviews = pd.read_csv("data/raw/reviews.csv")
    calendar = pd.read_csv("data/raw/calendar.csv")
    return listings, reviews, calendar

listings, reviews, calendar = extract()

# profile = pd.DataFrame({
#     "dtype": listings.dtypes,
#     "missing_%": (listings.isnull().mean() * 100).round(1),
#     "unique": listings.nunique(),
#     "example": listings.iloc[0],
# })

# print("--- LISTINGS SAMPLE ---")
# print(listings.head(3))  # Poora dataset print karne ke bajaye sirf 3 rows

# print("\n--- COLUMN PROFILE ---")
# print(profile)

# remive the license column bcz it has no data in it

listings = listings.drop(columns=["license"])

# check square_feet

# print(listings.loc[listings["square_feet"].notna(),"square_feet"])

# as we see we only have 2.5% of data and this 5 dont usaually identify a pattern so drop the square feet as well

listings = listings.drop(columns=["square_feet"])

# check for secure deposit
# print(listings["security_deposit"].isna().sum())

#remove $ and comma
listings["security_deposit"] = listings["security_deposit"].astype(str).str.replace('$','',regex=False).str.replace(',','',regex=False)
# convert into number
listings["security_deposit"] = pd.to_numeric(listings["security_deposit"],errors="coerce")
# fill to 0
listings["security_deposit"] = listings["security_deposit"].fillna(0)
# check the data of column after security deposit
print(listings["security_deposit"].isna().sum())
print(listings["security_deposit"].value_counts())

profile = pd.DataFrame({
    "dtype": listings.dtypes,
    "missing_%": (listings.isnull().mean() * 100).round(1),
    "unique": listings.nunique(),
    "example": listings.iloc[0],
})
print(profile)
