import pandas as pd
import numpy as np

def extract():
    listing = pd.read_csv("data/raw/listings.csv")
    reviews = pd.read_csv("data/raw/reviews.csv")
    calendar=pd.read_csv("data/raw/calendar.csv")
    return listing,reviews,calendar

listing,reviews,calendar = extract()
print(f"listing",listing)