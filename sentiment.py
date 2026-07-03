import pandas as pd
from textblob import TextBlob

# Read the Excel file
df = pd.read_excel("Insurance+Customer+Feedback.xlsx")

# Function to classify sentiment
def analyze_sentiment(text):
    text = str(text)
    polarity = TextBlob(text).sentiment.polarity

    if polarity > 0.1:
        return "Positive"
    elif polarity < -0.1:
        return "Negative"
    else:
        return "Neutral"

# Add Sentiment column
df["Sentiment"] = df["Feedback"].apply(analyze_sentiment)

# Save the updated file
df.to_excel("Insurance Customer Feedback with Sentiment.xlsx", index=False)

print("Sentiment analysis completed successfully!")