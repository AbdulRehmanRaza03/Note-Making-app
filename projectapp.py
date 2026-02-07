import streamlit as st
import os

# Directory where notes are saved
NOTES_DIR = "notes"

# Create the notes directory if it doesn't exist
os.makedirs(NOTES_DIR, exist_ok=True)

# Helper functions
def get_note_titles():
    return [f.replace(".txt", "") for f in os.listdir(NOTES_DIR) if f.endswith(".txt")]

def save_note(title, content):
    with open(os.path.join(NOTES_DIR, f"{title}.txt"), "w", encoding="utf-8") as f:
        f.write(content)

def load_note(title):
    try:
        with open(os.path.join(NOTES_DIR, f"{title}.txt"), "r", encoding="utf-8") as f:
            return f.read()
    except FileNotFoundError:
        return ""

def delete_note(title):
    try:
        os.remove(os.path.join(NOTES_DIR, f"{title}.txt"))
    except FileNotFoundError:
        pass

# Streamlit UI
st.title("📝 My Note-Taking App")

menu = st.sidebar.selectbox("Menu", ["Create Note", "View Notes", "Delete Note"])

if menu == "Create Note":
    st.subheader("Create a New Note")
    title = st.text_input("Note Title")
    content = st.text_area("Note Content", height=300)

    if st.button("Save Note"):
        if title.strip() == "":
            st.warning("Title cannot be empty.")
        else:
            save_note(title, content)
            st.success(f"Note '{title}' saved!")

elif menu == "View Notes":
    st.subheader("Your Notes")
    titles = get_note_titles()
    if titles:
        selected = st.selectbox("Select a Note", titles)
        note_content = load_note(selected)
        st.text_area("Note Content", note_content, height=300, disabled=True)
    else:
        st.info("No notes found.")

elif menu == "Delete Note":
    st.subheader("Delete a Note")
    titles = get_note_titles()
    if titles:
        selected = st.selectbox("Select a Note to Delete", titles)
        if st.button("Delete"):
            delete_note(selected)
            st.success(f"Note '{selected}' deleted!")
    else:
        st.info("No notes available to delete.")