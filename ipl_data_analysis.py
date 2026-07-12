import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Load dataset
# Download IPL matches dataset from Kaggle and place it in the same folder
df = pd.read_csv("matches.csv")

# Display first 5 rows
print("First 5 Rows:")
print(df.head())

# Dataset information
print("\nDataset Information:")
print(df.info())

# Check for missing values
print("\nMissing Values:")
print(df.isnull().sum())

# -------------------------------
# Top 10 Teams by Number of Wins
# -------------------------------
team_wins = df['winner'].value_counts().head(10)

print("\nTop Teams by Wins:")
print(team_wins)

plt.figure(figsize=(10,5))
team_wins.plot(kind='bar')
plt.title("Top IPL Teams by Wins")
plt.xlabel("Team")
plt.ylabel("Number of Wins")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# -------------------------------
# Toss Decision Analysis
# -------------------------------
toss_decisions = df['toss_decision'].value_counts()

print("\nToss Decisions:")
print(toss_decisions)

plt.figure(figsize=(6,6))
plt.pie(
    toss_decisions,
    labels=toss_decisions.index,
    autopct='%1.1f%%'
)
plt.title("Toss Decision Distribution")
plt.show()

# -------------------------------
# Matches Played Per Season
# -------------------------------
matches_per_season = df['season'].value_counts().sort_index()

print("\nMatches Per Season:")
print(matches_per_season)

plt.figure(figsize=(10,5))
plt.plot(matches_per_season.index, matches_per_season.values, marker='o')
plt.title("IPL Matches Played Per Season")
plt.xlabel("Season")
plt.ylabel("Number of Matches")
plt.grid(True)
plt.show()

# -------------------------------
# Most Successful Toss Winning Teams
# -------------------------------
toss_winners = df['toss_winner'].value_counts().head(10)

print("\nTop Toss Winning Teams:")
print(toss_winners)

plt.figure(figsize=(10,5))
toss_winners.plot(kind='bar')
plt.title("Top Teams Winning Tosses")
plt.xlabel("Team")
plt.ylabel("Number of Toss Wins")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# -------------------------------
# Percentage of Matches Won by Toss Winner
# -------------------------------
toss_match_win = (df['toss_winner'] == df['winner']).sum()
total_matches = len(df)

percentage = (toss_match_win / total_matches) * 100

print("\nPercentage of Matches Won by Toss Winner:")
print(f"{percentage:.2f}%")

# -------------------------------
# Top Venues by Number of Matches
# -------------------------------
venues = df['venue'].value_counts().head(10)

print("\nTop Venues:")
print(venues)

plt.figure(figsize=(10,5))
venues.plot(kind='bar')
plt.title("Top IPL Venues by Matches Hosted")
plt.xlabel("Venue")
plt.ylabel("Number of Matches")
plt.xticks(rotation=90)
plt.tight_layout()
plt.show()

print("\nAnalysis Completed Successfully!")