import re


# Split transcript into sentences
def split_sentences(text):
    text = re.sub(r'\s+', ' ', text)
    sentences = re.split(r'[.!?]', text)

    return [s.strip() for s in sentences if s.strip()]


# Generate questions
def generate_questions(text):

    sentences = split_sentences(text)

    questions = []

    invalid_topics = {
        "one", "this", "these", "those",
        "here", "there", "it", "that"
    }

    for sentence in sentences:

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