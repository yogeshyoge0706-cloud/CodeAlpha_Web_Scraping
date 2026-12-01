
import pandas as pd
import matplotlib.pyplot as plt

# Step 1: Load cleaned dataset
df = pd.read_csv("cleaned_books_dataset.csv")

# Step 2: Display basic information
print("DATASET OVERVIEW")
print("----------------")
print("Total Books:", len(df))
print("\nDataset Columns:")
print(df.columns.tolist())

# Step 3: Calculate statistics
print("\nPRICE ANALYSIS")
print("Average Price:", round(df["Price"].mean(), 2))
print("Maximum Price:", round(df["Price"].max(), 2))
print("Minimum Price:", round(df["Price"].min(), 2))

# Step 4: Find most expensive book
most_expensive = df.loc[df["Price"].idxmax()]

print("\nMost Expensive Book:")
print("Title:", most_expensive["Title"])
print("Price:", most_expensive["Price"])

# Step 5: Find cheapest book
cheapest = df.loc[df["Price"].idxmin()]

print("\nCheapest Book:")
print("Title:", cheapest["Title"])
print("Price:", cheapest["Price"])

# Step 6: Rating analysis
print("\nRATING DISTRIBUTION")
print(df["Rating"].value_counts().sort_index())

# GRAPH 1: Book price distribution
plt.figure(figsize=(8, 5))
plt.hist(df["Price"].dropna(), bins=20, edgecolor="black")
plt.title("Distribution of Book Prices")
plt.xlabel("Price (£)")
plt.ylabel("Number of Books")
plt.tight_layout()
plt.savefig("price_distribution.png")
plt.show()

# GRAPH 2: Rating distribution
plt.figure(figsize=(8, 5))
df["Rating"].value_counts().sort_index().plot(
    kind="bar", edgecolor="black"
)
plt.title("Distribution of Book Ratings")
plt.xlabel("Rating (1 to 5 Stars)")
plt.ylabel("Number of Books")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig("rating_distribution.png")
plt.show()

# GRAPH 3: Top 10 expensive books
top_books = df.nlargest(10, "Price")

plt.figure(figsize=(11, 6))
plt.barh(top_books["Title"], top_books["Price"])
plt.title("Top 10 Most Expensive Books")
plt.xlabel("Price (£)")
plt.ylabel("Book Title")
plt.gca().invert_yaxis()
plt.tight_layout()
plt.savefig("top_10_expensive_books.png")
plt.show()

# GRAPH 4: Average price by rating
average_price = df.groupby("Rating")["Price"].mean()

plt.figure(figsize=(8, 5))
average_price.plot(kind="bar", edgecolor="black")
plt.title("Average Book Price by Rating")
plt.xlabel("Rating (1 to 5 Stars)")
plt.ylabel("Average Price (£)")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig("average_price_by_rating.png")
plt.show()

print("\nAnalysis and Visualization Completed!")
print("Four graphs have been saved successfully.")
