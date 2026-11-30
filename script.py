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
square_feet = listings.square_feet.notna()

profile = pd.DataFrame({
    "dtype": listings.dtypes,
    "missing_%": (listings.isnull().mean() * 100).round(1),
    "unique": listings.nunique(),
    "example": listings.iloc[0],
})
print(profile)
