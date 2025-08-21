from textblob import TextBlob

def analyze_sentiment(text):
    blob = TextBlob(text)
    polarity = blob.sentiment.polarity

    if polarity > 0:
        sentiment = "Positive"
    elif polarity < 0:
        sentiment = "Negative"
    else:
        sentiment = "Neutral"

    print(f"\nInput Text: {text}")
    print(f"Sentiment: {sentiment}")
    print(f"Polarity Score: {polarity:.2f}")

if __name__ == "__main__":
    user_input = input("Enter a sentence: ")
    analyze_sentiment(user_input)

