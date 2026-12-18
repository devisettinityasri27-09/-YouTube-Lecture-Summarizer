
import re
from collections import Counter
from nltk.corpus import stopwords


# Load cleaned transcript
def load_cleaned_text():
    with open("outputs/cleaned_transcript.txt", "r", encoding="utf-8") as file:
        return file.read()


# Extract important keywords
def extract_keywords(text):
    words = re.findall(r'\b[a-zA-Z]+\b', text.lower())

    stop_words = set(stopwords.words("english"))

    custom_stopwords = {
        "going", "lets", "see", "want",
        "one", "get", "like", "really",
        "also", "just", "well", "now",
        "use", "print", "code", "program",
        "run", "first", "two", "called",
        "let", "true", "value", "need"
    }

    stop_words.update(custom_stopwords)

    filtered_words = [
        word for word in words
        if word not in stop_words
    ]

    return filtered_words


# Calculate keyword frequency
def calculate_keyword_frequency(words):
    return Counter(words)


# Extract important topics
def extract_topics(word_frequency, number=10):
    return word_frequency.most_common(number)


# Save topics to a text file
def save_topics(topics):
    with open("outputs/topics.txt", "w", encoding="utf-8") as file:
        file.write("YouTube Lecture Topics\n")
        file.write("----------------------\n")

        for index, (topic, count) in enumerate(topics, start=1):
            file.write(f"{index}. {topic.title()} - {count}\n")


# Load transcript
text = load_cleaned_text()

# Extract keywords
keywords = extract_keywords(text)

# Calculate frequencies
word_frequency = calculate_keyword_frequency(keywords)

# Extract topics
topics = extract_topics(word_frequency, 10)

# Display topics
print("YouTube Lecture Topics")
print("----------------------")

for index, (topic, count) in enumerate(topics, start=1):
    print(f"{index}. {topic.title()} - {count}")

# Save topics
save_topics(topics)

print("\nTopics saved successfully!")
print("File location: outputs/topics.txt")
