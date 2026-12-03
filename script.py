import pandas as pd
import numpy as np

# Display settings
pd.set_option("display.max_rows", None)
pd.set_option("display.max_columns", None)
pd.set_option("display.width", 1000)

def extract():
    listings = pd.read_csv("data/raw/listings.csv")
    reviews = pd.read_csv("data/raw/reviews.csv")
    calendar = pd.read_csv("data/raw/calendar.csv")
    return listings, reviews, calendar

def clean_currency(df, columns, fill_na=None,errors="coerce"):
    for col in columns:
        if col in df.columns:
            df[col] = (
                df[col]
                .astype(str)
                .str.replace("$", "", regex=False)
                .str.replace(",", "", regex=False)
            )
            df[col] = pd.to_numeric(df[col], errors=errors)
        else:
            print(f"this column {col} has this error: {errors}")
        if fill_na is not None:
                df[col] = df[col].fillna(fill_na)
    return df


# 1. Extract
listings, reviews, calendar = extract()

# 2. Drop useless columns (ek hi line mein)
listings = listings.drop(columns=["license", "square_feet"], errors="raise")

# 3. Clean currency columns
# Jin columns mein missing ka matlab 0 hai (jaise deposit, cleaning_fee)
listings = clean_currency(listings, ["security_deposit"], fill_na=0)

# Jin columns mein missing ko NaN hi rehne dena hai (jaise price)
listings = clean_currency(listings, ["price"],errors="coerce")

# Aap isi function ko calendar par bhi use kar sakte hain:
# calendar = clean_currency(calendar, ["price"])

# weekly and monthly price 
listings = clean_currency(listings,["weekly_price"])
listings = clean_currency(listings,["monthly_price"])

# notes
# print(listings["notes"].isna().sum())

listings["notes"] = listings["notes"].fillna("Not Provided")
listings["space"]=listings["space"].fillna("Not Provided")
listings["neighborhood_overview"]=listings["neighborhood_overview"].fillna("Not Provided")
listings["summary"]=listings["summary"].fillna("Not Provided")
listings["transit"]=listings["transit"].fillna("Not Provided")
listings["host_about"]=listings["host_about"].fillna("Not Provided")

# 4. Profile check
profile = pd.DataFrame({
    "dtype": listings.dtypes,
    "missing_%": (listings.isnull().mean() * 100).round(1),
    "unique": listings.nunique(),
    "example": listings.iloc[0],
})
print(profile)
