
import pandas as pd

# Step 1: Load the scraped dataset
df = pd.read_csv("books_dataset.csv")

print("Original Dataset:")
print(df.head())

# Step 2: Check dataset information
print("\nDataset Information:")
print(df.info())

# Step 3: Check missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Step 4: Remove duplicate records
df = df.drop_duplicates(subset=["Title"])

# Step 5: Remove unnecessary spaces
df["Title"] = df["Title"].astype("string").str.strip()

# Step 6: Clean price and convert to numeric
df["Price"] = (
    df["Price"]
    .astype(str)
    .str.replace("£", "", regex=False)
    .str.replace("Â", "", regex=False)
)

df["Price"] = pd.to_numeric(df["Price"], errors="coerce")

# Step 7: Convert ratings into numbers
rating_mapping = {
    "One": 1,
    "Two": 2,
    "Three": 3,
    "Four": 4,
    "Five": 5
}

df["Rating"] = df["Rating"].map(rating_mapping)

# Step 8: Clean availability
df["Availability"] = (
    df["Availability"]
    .astype("string")
    .str.strip()
)

df["Availability"] = df["Availability"].fillna("Unknown")

# Step 9: Remove rows with missing essential values
df = df.dropna(subset=["Title", "Price"])

# Step 10: Reset row indexes
df = df.reset_index(drop=True)

# Step 11: Save cleaned dataset
df.to_csv("cleaned_books_dataset.csv", index=False)

# Step 12: Display final results
print("\nCleaned Dataset:")
print(df.head())

print("\nFinal Dataset Information:")
print(df.info())

print("\nTotal Books:", len(df))
print("Average Price:", round(df["Price"].mean(), 2))
print("Average Rating:", round(df["Rating"].mean(), 2))

print("\nData Cleaning Completed Successfully!")
