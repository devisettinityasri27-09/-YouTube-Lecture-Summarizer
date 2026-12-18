import nltk
import re
from nltk.tokenize import sent_tokenize
from collections import Counter


# Load original transcript
def load_original_text():
    with open("outputs/transcript.txt", "r", encoding="utf-8") as file:
        return file.read()


# Load cleaned transcript
def load_cleaned_text():
    with open("outputs/cleaned_transcript.txt", "r", encoding="utf-8") as file:
        return file.read()


# Split original transcript into sentences
def split_sentences(text):
    return sent_tokenize(text)


# Calculate word frequencies
def calculate_word_frequencies(text):
    words = re.findall(r'\b[a-zA-Z0-9]+\b', text.lower())
    return Counter(words)


# Calculate sentence scores
def calculate_sentence_scores(sentences, word_frequency):
    sentence_scores = []

    for sentence in sentences:
        words = re.findall(r'\b[a-zA-Z0-9]+\b', sentence.lower())

        score = sum(word_frequency[word] for word in words)

        sentence_scores.append(score)

    return sentence_scores


# Generate summary
def generate_summary(sentences, sentence_scores, number=10):

    important_indices = sorted(
        range(len(sentences)),
        key=lambda i: sentence_scores[i],
        reverse=True
    )[:number]

    # Maintain original lecture order
    important_indices.sort()

    summary = [
        sentences[i] for i in important_indices
    ]

    return summary


# Load transcripts
original_text = load_original_text()
cleaned_text = load_cleaned_text()

# Split original transcript
sentences = split_sentences(original_text)

# Calculate word frequencies from cleaned transcript
word_frequency = calculate_word_frequencies(cleaned_text)

# Calculate sentence scores
sentence_scores = calculate_sentence_scores(
    sentences,
    word_frequency
)

# Generate summary
summary = generate_summary(
    sentences,
    sentence_scores,
    10
)

# Save summary
with open("outputs/summary.txt", "w", encoding="utf-8") as file:

    for sentence in summary:
        file.write(sentence + "\n")


# Display summary
print("Summary generated successfully!")

print("\nYour Summary:\n")

for sentence in summary:
    print(sentence)

print("\nTotal original sentences:", len(sentences))
print("Summary sentences:", len(summary))

print("\nSummary saved to outputs/summary.txt")