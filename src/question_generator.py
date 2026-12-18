import re


# Load original transcript
def load_transcript():
    with open("outputs/transcript.txt", "r", encoding="utf-8") as file:
        return file.read()


# Split transcript into sentences
def split_sentences(text):
    text = re.sub(r'\s+', ' ', text)
    sentences = re.split(r'[.!?]', text)

    return [s.strip() for s in sentences if s.strip()]


# Generate questions
def generate_questions(sentences):
    questions = []

    invalid_topics = {
        "one", "this", "these", "those",
        "here", "there", "it", "that"
    }

    for sentence in sentences:

        # Check sentences containing "is"
        match = re.match(
            r'^([A-Za-z][A-Za-z0-9]*)\s+is\s+(?:a|an|the)\b',
            sentence,
            re.IGNORECASE
        )

        if match:
            topic = match.group(1)

            if topic.lower() not in invalid_topics:
                questions.append(f"What is {topic}?")

        else:
            # Check sentences containing "are"
            match = re.match(
                r'^([A-Za-z][A-Za-z0-9]*)\s+are\s+(?:a|an|the)\b',
                sentence,
                re.IGNORECASE
            )

            if match:
                topic = match.group(1)

                if topic.lower() not in invalid_topics:
                    questions.append(f"What are {topic}?")


    # Remove duplicate questions
    questions = list(dict.fromkeys(questions))

    return questions


# Main program
text = load_transcript()

sentences = split_sentences(text)

questions = generate_questions(sentences)


# Display questions
print("Generated Questions")
print("-------------------")

for index, question in enumerate(questions[:20], start=1):
    print(f"{index}. {question}")


# Save questions
with open("outputs/questions.txt", "w", encoding="utf-8") as file:

    for question in questions:
        file.write(question + "\n")


print("\nQuestions generated successfully!")
print("File location: outputs/questions.txt")
print("Total questions:", len(questions))