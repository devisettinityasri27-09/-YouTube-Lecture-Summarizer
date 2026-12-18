import re
from nltk.corpus import stopwords


def load_transcript():
    with open("outputs/transcript.txt", "r", encoding="utf-8") as file:
        return file.read()


def convert_lowercase(text):
    return text.lower()


def remove_special_characters(text):
    return re.sub(r'[^a-zA-Z0-9\s.!?]', '', text)


def remove_extra_spaces(text):
    return re.sub(r'\s+', ' ', text).strip()


def remove_stopwords(text):
    stop_words = set(stopwords.words("english"))

    words = text.split()

    filtered_words = [word for word in words if word not in stop_words]

    return " ".join(filtered_words)


# Load original transcript
text = load_transcript()

# Preprocessing
text = convert_lowercase(text)
text = remove_special_characters(text)
text = remove_extra_spaces(text)

clean_text = remove_stopwords(text)

# Display results
print("Cleaned Text:")
print(clean_text[:500])

print("\nTotal characters:", len(clean_text))

# Save cleaned transcript
with open("outputs/cleaned_transcript.txt", "w", encoding="utf-8") as file:
    file.write(clean_text)

print("\nCleaned transcript saved successfully!")