# 📝 My Note-Taking App (Streamlit)

A simple and user-friendly **Note-Taking Web Application** built using **Python and Streamlit**.  
This app allows users to create, view, and delete notes, with data stored locally using file handling.

---

## 🌐 Live Demo

👉 https://note-making-app.streamlit.app/

---

## 🚀 Features

- 🆕 Create New Notes  
- 📂 View Saved Notes  
- ❌ Delete Notes  
- 📁 Automatic Notes Directory Creation  
- 💾 Persistent Local Storage using `.txt` files  
- 🖥️ Clean and Interactive UI  

---

## 🛠️ Technologies Used

- Python  
- Streamlit  
- OS Module  
- File Handling (Read / Write / Delete)  

---

## 💡 Core Concepts & Skills Demonstrated

### 📌 1. File Handling
- Creating text files
- Reading file content
- Writing data to files
- Deleting files
- Using UTF-8 encoding

### 📌 2. Directory Management
- Automatically creating folders using:
  ```python
  os.makedirs(NOTES_DIR, exist_ok=True)
  ```

### 📌 3. Modular Programming
- Separate helper functions:
  - `save_note()`
  - `load_note()`
  - `delete_note()`
  - `get_note_titles()`

### 📌 4. Exception Handling
- Handling missing files using:
  ```python
  try-except FileNotFoundError
  ```

### 📌 5. Streamlit UI Components
- `st.title()`
- `st.subheader()`
- `st.text_input()`
- `st.text_area()`
- `st.selectbox()`
- `st.button()`
- `st.sidebar`
- `st.success()`, `st.warning()`, `st.info()`

### 📌 6. Conditional Logic
- Menu-based navigation
- Input validation (empty title check)
- Dynamic content rendering

### 📌 7. Structured Project Organization
- Folder-based storage system
- Clean and maintainable code structure

---

## 📂 Project Structure

note-taking-app/  
│  
├── app.py  
├── notes/  
├── README.md  
└── requirements.txt  

---

## ▶️ How to Run Locally

1. Clone the repository:

git clone https://github.com/your-username/note-taking-app.git  

2. Navigate to project directory:

cd note-taking-app  

3. Install dependencies:

pip install streamlit  

4. Run the app:

streamlit run app.py  

---

## 📦 Requirements

Add this in `requirements.txt`:

streamlit  

---

## 🎯 Future Improvements

- Edit Note Feature  
- Search Notes Functionality  
- User Authentication  
- Database Integration (SQLite)  
- Cloud Storage Support  
- Rich Text Formatting  

---

## 👨‍💻 Author

Developed by Abdul  
BS Data Science Student  
Focused on Building Practical Python Applications 🚀  

---

## ⭐ Support

If you found this project helpful, give it a ⭐ on GitHub!
