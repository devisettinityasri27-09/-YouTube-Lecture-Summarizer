import streamlit as st

from src.transcript import get_transcript

from src.summarizer import (
    split_sentences,
    calculate_word_frequencies,
    calculate_sentence_scores,
    generate_summary
)

from src.topic_extractor import (
    extract_keywords,
    calculate_keyword_frequency,
    extract_topics
)

from src.question_generator import generate_questions

from src.notes_generator import generate_notes, save_notes

from src.pdf_generator import save_notes_as_pdf


# Page configuration
st.set_page_config(
    page_title="YouTube Lecture Summarizer",
    page_icon="📚",
    layout="wide"
)


# Main heading
st.title("📚 YouTube Lecture Summarizer")

st.write(
    "Convert YouTube lectures into simple study notes, "
    "summaries, important topics, and practice questions."
)


# YouTube URL input
st.subheader("Enter YouTube Video")

youtube_url = st.text_input(
    "Paste your YouTube video URL here:"
)


# Generate button
if st.button("Generate Study Notes"):

    if youtube_url:

        # Extract transcript
        with st.spinner("Extracting transcript..."):

            transcript = get_transcript(youtube_url)

        if transcript:

            # Save transcript
            with open("outputs/transcript.txt", "w", encoding="utf-8") as file:
                file.write(transcript)

            st.success("Transcript extracted successfully!")

            # Display transcript
            st.subheader("📄 Transcript Preview")

            st.text_area(
                "Extracted Transcript",
                transcript[:2000],
                height=250
            )


            # Generate summary
            with st.spinner("Generating summary..."):

                sentences = split_sentences(transcript)

                word_frequency = calculate_word_frequencies(transcript)

                sentence_scores = calculate_sentence_scores(
                    sentences,
                    word_frequency
                )

                summary = generate_summary(
                    sentences,
                    sentence_scores,
                    10
                )


            # Display summary
            st.subheader("📝 Lecture Summary")

            for sentence in summary:
                st.write("•", sentence)


            # Save summary
            with open("outputs/summary.txt", "w", encoding="utf-8") as file:

                for sentence in summary:
                    file.write(sentence + "\n")

            st.success("Summary generated successfully!")


            # Extract topics
            with st.spinner("Extracting important topics..."):

                keywords = extract_keywords(transcript)

                keyword_frequency = calculate_keyword_frequency(keywords)

                topics = extract_topics(keyword_frequency, 10)


            # Display topics
            st.subheader("🔑 Important Lecture Topics")

            for index, (topic, count) in enumerate(topics, start=1):
                st.write(f"{index}. **{topic.title()}**")


            # Save topics
            with open("outputs/topics.txt", "w", encoding="utf-8") as file:

                file.write("YouTube Lecture Topics\n")
                file.write("----------------------\n")

                for index, (topic, count) in enumerate(topics, start=1):
                    file.write(f"{index}. {topic.title()} - {count}\n")

            st.success("Topics extracted successfully!")


            # Generate questions
            with st.spinner("Generating practice questions..."):

                questions = generate_questions(transcript)


            # Display questions
            st.subheader("❓ Practice Questions")

            if questions:

                for index, question in enumerate(questions, start=1):
                    st.write(f"{index}. {question}")

            else:
                st.info("No suitable questions could be generated from this lecture.")


            # Save questions
            with open("outputs/questions.txt", "w", encoding="utf-8") as file:

                for question in questions:
                    file.write(question + "\n")

            st.success("Question generation completed!")


            # Generate complete study notes
            with st.spinner("Preparing complete study notes..."):

                notes = generate_notes(
                    summary,
                    topics,
                    questions
                )

                save_notes(notes)


            # Display complete study notes
            st.subheader("📚 Complete Study Notes")

            st.text_area(
                "Your Generated Study Notes",
                notes,
                height=400
            )

            st.success("Complete study notes generated successfully!")


            # Generate PDF
            with st.spinner("Creating PDF..."):

                pdf_path = save_notes_as_pdf(notes)

                with open(pdf_path, "rb") as pdf_file:
                    pdf_data = pdf_file.read()


            # PDF download button
            st.subheader("📥 Download Your Notes")

            st.download_button(
                label="Download Study Notes as PDF",
                data=pdf_data,
                file_name="YouTube_Lecture_Study_Notes.pdf",
                mime="application/pdf"
            )

            st.success("PDF generated successfully!")


        else:

            st.error(
                "Unable to extract transcript. Please check the YouTube URL."
            )

    else:

        st.warning("Please enter a YouTube URL.")