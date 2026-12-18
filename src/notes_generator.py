# Load summary
def load_summary():
    with open("outputs/summary.txt", "r", encoding="utf-8") as file:
        return file.read()


# Load topics
def load_topics():
    with open("outputs/topics.txt", "r", encoding="utf-8") as file:
        return file.read()


# Load questions
def load_questions():
    with open("outputs/questions.txt", "r", encoding="utf-8") as file:
        return file.read()


# Generate study notes
def generate_notes(summary, topics, questions):

    notes = ""

    notes += "YOUTUBE LECTURE STUDY NOTES\n"
    notes += "=" * 40 + "\n\n"

    notes += "1. LECTURE SUMMARY\n"
    notes += "-" * 30 + "\n"
    notes += summary + "\n\n"

    notes += "2. IMPORTANT TOPICS\n"
    notes += "-" * 30 + "\n"
    notes += topics + "\n\n"

    notes += "3. PRACTICE QUESTIONS\n"
    notes += "-" * 30 + "\n"
    notes += questions + "\n"

    return notes


# Load all data
summary = load_summary()
topics = load_topics()
questions = load_questions()


# Generate notes
notes = generate_notes(summary, topics, questions)


# Save study notes
with open("outputs/study_notes.txt", "w", encoding="utf-8") as file:
    file.write(notes)


print("Study notes generated successfully!")

print("\nYour Study Notes:\n")
print(notes)

print("\nFile saved: outputs/study_notes.txt")