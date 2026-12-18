# Generate complete study notes
def generate_notes(summary, topics, questions):

    notes = ""

    notes += "YOUTUBE LECTURE STUDY NOTES\n"
    notes += "=" * 40 + "\n\n"

    notes += "1. LECTURE SUMMARY\n"
    notes += "-" * 30 + "\n"

    for sentence in summary:
        notes += "• " + sentence + "\n"

    notes += "\n2. IMPORTANT TOPICS\n"
    notes += "-" * 30 + "\n"

    for index, (topic, count) in enumerate(topics, start=1):
        notes += f"{index}. {topic.title()}\n"

    notes += "\n3. PRACTICE QUESTIONS\n"
    notes += "-" * 30 + "\n"

    if questions:
        for index, question in enumerate(questions, start=1):
            notes += f"{index}. {question}\n"
    else:
        notes += "No questions generated.\n"

    return notes


# Save study notes
def save_notes(notes):

    with open("outputs/study_notes.txt", "w", encoding="utf-8") as file:
        file.write(notes)