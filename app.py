import streamlit as st
import time
import json
import urllib.request
import urllib.error

# ==========================================
# NOVA AI - LEARN BEYOND LIMITS
# ==========================================

st.set_page_config(
    page_title="NOVA AI | Learn Beyond Limits",
    page_icon="✦",
    layout="wide"
)

# ==========================================
# SESSION STATE
# ==========================================

defaults = {
    "name": "",
    "subject": "Python",
    "page": "Home",
    "notes": "",
    "note_title": "My Study Notes",
    "vault_files": [],
    "vault_subject": "Python",
    "vault_preview_id": None,
    "tutor_history": [],
    "quiz_started": False,
    "quiz_submitted": False,
    "quiz_subject": "Python",
    "quiz_difficulty": "Easy",
    "quiz_deadline": 0,
    "quiz_attempt": 0,
    "quiz_history": []
}

for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value


# ==========================================
# ORIGINAL QUIZ BANK
# ==========================================

quiz_bank = {
    "Python": {
        "Easy": [
            ("Which keyword is used to define a function?",
             ["function", "def", "define", "fun"], "def",
             "The def keyword defines a function."),
            ("Which data type stores True or False?",
             ["int", "str", "bool", "list"], "bool",
             "Boolean stores True or False."),
            ("Which function displays output?",
             ["input()", "print()", "show()", "display()"], "print()",
             "The print() function displays output."),
            ("Which symbol is used for comments?",
             ["//", "#", "/*", "--"], "#",
             "Python uses # for single-line comments."),
            ("Which collection is mutable?",
             ["Tuple", "String", "List", "Integer"], "List",
             "Lists can be modified.")
        ],
        "Medium": [
            ("Which collection is immutable?",
             ["List", "Dictionary", "Set", "Tuple"], "Tuple",
             "Tuples cannot be modified after creation."),
            ("What does len() return?",
             ["Length", "Type", "Value", "Index"], "Length",
             "len() returns the number of items."),
            ("Which operator performs floor division?",
             ["/", "//", "%", "**"], "//",
             "// performs floor division."),
            ("Which method adds an item to a list?",
             ["add()", "append()", "insertAll()", "push()"], "append()",
             "append() adds an item to the end of a list."),
            ("Which keyword is used for a loop?",
             ["repeat", "loop", "for", "iterate"], "for",
             "The for keyword creates a loop.")
        ],
        "Hard": [
            ("Which method creates an iterator?",
             ["__iter__", "__next__", "__init__", "__str__"], "__iter__",
             "__iter__ returns an iterator."),
            ("What is a lambda function?",
             ["Anonymous function", "Loop", "Class", "Module"],
             "Anonymous function",
             "Lambda creates a small anonymous function."),
            ("Which keyword handles exceptions?",
             ["catch", "error", "except", "handle"], "except",
             "except handles exceptions in Python."),
            ("What is list comprehension?",
             ["A concise way to create lists", "A type of loop only",
              "A database", "A function argument"],
             "A concise way to create lists",
             "List comprehension creates lists using a compact syntax."),
            ("Which keyword creates a generator?",
             ["return", "yield", "generate", "next"], "yield",
             "yield produces values from a generator.")
        ]
    },

    "DBMS": {
        "Easy": [
            ("What does DBMS stand for?",
             ["Database Management System", "Data Machine System",
              "Digital Base System", "Database Machine Software"],
             "Database Management System",
             "DBMS stands for Database Management System."),
            ("Which language manages relational databases?",
             ["HTML", "SQL", "CSS", "XML"], "SQL",
             "SQL is used to manage relational databases."),
            ("Which key uniquely identifies a record?",
             ["Foreign Key", "Primary Key", "Duplicate Key", "Null Key"],
             "Primary Key",
             "A primary key uniquely identifies a record."),
            ("Which command retrieves records?",
             ["INSERT", "UPDATE", "SELECT", "DELETE"], "SELECT",
             "SELECT retrieves data from tables."),
            ("What is a database?",
             ["Organized collection of data", "Programming language",
              "Hardware device", "Operating system"],
             "Organized collection of data",
             "A database stores organized information.")
        ],
        "Medium": [
            ("Which join returns matching records?",
             ["INNER JOIN", "CROSS JOIN", "FULL JOIN", "SELF JOIN"],
             "INNER JOIN", "INNER JOIN returns matching rows."),
            ("What is a foreign key?",
             ["Unique identifier", "Reference to another table",
              "Duplicate record", "Table name"],
             "Reference to another table",
             "A foreign key references a key in another table."),
            ("Which command modifies existing records?",
             ["INSERT", "UPDATE", "CREATE", "DROP"], "UPDATE",
             "UPDATE modifies existing table records."),
            ("What is a candidate key?",
             ["An attribute set that can uniquely identify records",
              "A duplicate key", "A table name", "A database command"],
             "An attribute set that can uniquely identify records",
             "Candidate keys can uniquely identify records."),
            ("Which command creates a table?",
             ["MAKE", "BUILD", "CREATE", "INSERT"], "CREATE",
             "CREATE is used to create database objects.")
        ],
        "Hard": [
            ("Which normal form addresses transitive dependency?",
             ["1NF", "2NF", "3NF", "4NF"], "3NF",
             "Third Normal Form addresses transitive dependencies."),
            ("What does ACID stand for?",
             ["Atomicity, Consistency, Isolation, Durability",
              "Accuracy, Control, Integrity, Data",
              "Access, Consistency, Index, Database",
              "Atomicity, Control, Index, Durability"],
             "Atomicity, Consistency, Isolation, Durability",
             "ACID describes important transaction properties."),
            ("Which command removes all rows but retains the table?",
             ["DROP", "TRUNCATE", "ALTER", "CREATE"], "TRUNCATE",
             "TRUNCATE removes table rows."),
            ("What is normalization?",
             ["Organizing data to reduce redundancy",
              "Deleting all tables", "Adding duplicate records",
              "Creating passwords"],
             "Organizing data to reduce redundancy",
             "Normalization reduces redundancy and improves data organization."),
            ("What is a deadlock?",
             ["Transactions waiting indefinitely for each other",
              "Deleting a table", "Creating a database", "Sorting records"],
             "Transactions waiting indefinitely for each other",
             "A deadlock occurs when transactions wait on each other's resources.")
        ]
    },

    "Artificial Intelligence": {
        "Easy": [
            ("What does AI stand for?",
             ["Artificial Intelligence", "Automatic Internet",
              "Advanced Information", "Applied Interface"],
             "Artificial Intelligence", "AI means Artificial Intelligence."),
            ("Which is a subset of AI?",
             ["Machine Learning", "Word Processing", "Typing",
              "File Management"],
             "Machine Learning", "Machine Learning is a subset of AI."),
            ("Which component performs calculations?",
             ["Monitor", "CPU", "Keyboard", "Mouse"], "CPU",
             "CPU executes instructions."),
            ("What is an intelligent agent?",
             ["An entity that perceives and acts", "A storage device",
              "A programming language", "A database"],
             "An entity that perceives and acts",
             "An agent perceives its environment and takes actions."),
            ("What is data?",
             ["Raw facts and information", "Only pictures",
              "Only software", "Only hardware"],
             "Raw facts and information",
             "Data represents facts and information.")
        ],
        "Medium": [
            ("What is supervised learning?",
             ["Learning with labelled data", "Learning without data",
              "Random guessing", "Manual typing"],
             "Learning with labelled data",
             "Supervised learning uses labelled training data."),
            ("What does NLP stand for?",
             ["Natural Language Processing", "Neural Logic Programming",
              "Network Learning Process", "New Language Protocol"],
             "Natural Language Processing",
             "NLP helps computers process human language."),
            ("What is unsupervised learning?",
             ["Learning from unlabelled data",
              "Learning from labelled data only", "Manual programming",
              "Hardware installation"],
             "Learning from unlabelled data",
             "Unsupervised learning finds patterns in unlabelled data."),
            ("What is a training dataset?",
             ["Data used to train a model", "A computer screen",
              "A programming language", "A database password"],
             "Data used to train a model",
             "Training data helps a model learn patterns."),
            ("What does GPU stand for?",
             ["Graphics Processing Unit", "General Program Utility",
              "Global Processing Unit", "Graphics Program User"],
             "Graphics Processing Unit",
             "GPU is designed for parallel processing.")
        ],
        "Hard": [
            ("What is overfitting?",
             ["Model learns training data too closely",
              "Model has no training data", "Model has no parameters",
              "Model predicts randomly"],
             "Model learns training data too closely",
             "Overfitting can reduce performance on unseen data."),
            ("What does PCA stand for?",
             ["Principal Component Analysis", "Primary Computing Algorithm",
              "Predictive Control Analysis", "Program Component Access"],
             "Principal Component Analysis",
             "PCA is a dimensionality reduction technique."),
            ("What is a loss function?",
             ["Measures prediction error", "Stores training data",
              "Creates hardware", "Displays images"],
             "Measures prediction error",
             "A loss function measures prediction error."),
            ("What is regularization?",
             ["A technique to reduce overfitting",
              "A method of deleting data", "A hardware component",
              "A database operation"],
             "A technique to reduce overfitting",
             "Regularization discourages overly complex models."),
            ("What is a confusion matrix?",
             ["A table comparing predicted and actual classes",
              "A programming language", "A storage device",
              "A neural network layer"],
             "A table comparing predicted and actual classes",
             "A confusion matrix summarizes classification results.")
        ]
    }
}


# ==========================================
# AI TUTOR LEARNING MODES
# ==========================================

learning_modes = {
    "Simple Explanation": (
        "Explain the topic in very simple beginner-friendly language. "
        "Use short sentences and define important terms."
    ),
    "Detailed Explanation": (
        "Give a thorough explanation with headings, definitions, "
        "working principles, important points and a conclusion."
    ),
    "Examples with Explanation": (
        "Explain the concept and give at least two clear practical "
        "examples. Explain how each example works."
    ),
    "Programs + Output": (
        "For programming questions, provide a complete runnable program, "
        "sample output and a line-by-line explanation. "
        "If the question is not about programming, explain it normally "
        "and include a relevant example."
    ),
    "Step-by-Step Problem Solving": (
        "Solve the problem step by step. Show the formula or method, "
        "each calculation, the final answer and a short verification."
    ),
    "5 Marks Exam Answer": (
        "Write an exam-ready 5-mark answer with a definition, "
        "clear explanation, important points and an example where useful."
    ),
    "10 Marks Exam Answer": (
        "Write a detailed exam-ready 10-mark answer with a definition, "
        "introduction, headings, detailed points, examples, and conclusion."
    )
}


# ==========================================
# OLLAMA AI ENGINE - FIXED HISTORY
# ==========================================

def ask_ollama(subject, mode, question, history):

    url = "http://localhost:11434/api/chat"

    system_prompt = (
        "You are NOVA AI, a reliable educational tutor. "
        "Answer questions from any academic subject. "
        "Be accurate, clear, student-friendly and well organized. "
        "Do not invent facts. If uncertain, say so. "
        f"The selected subject is {subject}. "
        f"The selected learning mode is {mode}. "
        f"Follow these mode instructions carefully: {learning_modes[mode]} "
        "Use the student's language when possible. "
        "For Telugu-English mixed questions, answer in simple "
        "Telenglish unless the student asks for another language."
    )

    messages = [
        {
            "role": "system",
            "content": system_prompt
        }
    ]

    # Corrected conversation history format
    previous_messages = history[:-1] if history else []

    for item in previous_messages[-8:]:
        if (
            isinstance(item, dict)
            and item.get("role") in ("user", "assistant")
            and isinstance(item.get("content"), str)
        ):
            messages.append({
                "role": item["role"],
                "content": item["content"]
            })

    # Add current question only once
    messages.append({
        "role": "user",
        "content": question
    })

    payload = {
        "model": "qwen2.5:3b",
        "messages": messages,
        "stream": False,
        "options": {
            "temperature": 0.4,
            "num_ctx": 4096
        }
    }

    data = json.dumps(payload).encode("utf-8")

    request = urllib.request.Request(
        url,
        data=data,
        headers={"Content-Type": "application/json"},
        method="POST"
    )

    try:
        with urllib.request.urlopen(request, timeout=240) as response:
            result = json.loads(response.read().decode("utf-8"))
            return result["message"]["content"]

    except urllib.error.URLError:
        return (
            "NOVA could not connect to Ollama.\n\n"
            "Please check whether Ollama is running."
        )

    except Exception as error:
        return (
            "Something went wrong while generating the answer.\n\n"
            f"Error: {str(error)}"
        )


# ==========================================
# DESIGN CONTINUES IN PART 2
# ==========================================
# ==========================================
# DESIGN - ORIGINAL
# ==========================================

st.markdown("""
<style>

.stApp {
    background-color: #090D14;
    color: #F5F7FA;
}

.block-container {
    max-width: 1100px;
    padding-top: 30px;
    padding-bottom: 45px;
}

h1, h2, h3 {
    color: #F5F7FA !important;
}

p, label {
    color: #B3C0D0;
}

.stTextInput input,
.stTextArea textarea {
    background: #121D2B;
    color: white;
    border: 1px solid #354B63;
    border-radius: 9px;
}

.stSelectbox div[data-baseweb="select"] > div {
    background: #121D2B;
    color: white;
    border: 1px solid #354B63;
    border-radius: 9px;
}

.stButton button,
.stDownloadButton button,
.stFormSubmitButton button {
    background: #087FE8;
    color: white;
    border: 1px solid #168BFF;
    border-radius: 9px;
    min-height: 44px;
    font-weight: 700;
}

.stButton button:hover,
.stDownloadButton button:hover,
.stFormSubmitButton button:hover {
    background: #0068CE;
    color: white;
}

[data-testid="stMetric"] {
    background: #121D2B;
    border: 1px solid #2A4058;
    padding: 15px;
    border-radius: 12px;
}

[data-testid="stProgressBar"] > div > div {
    background-color: #168BFF;
}

hr {
    border-color: #29394C;
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# HEADER - ORIGINAL
# ==========================================

left, right = st.columns([3, 1])

with left:
    st.title("NOVA ✦ AI")
    st.caption("LEARN BEYOND LIMITS")

with right:
    st.caption("PERSONAL LEARNING SPACE")

st.divider()


# ==========================================
# HOME PAGE - ORIGINAL
# ==========================================

if st.session_state.page == "Home":

    st.subheader("YOUR KNOWLEDGE. YOUR FUTURE.")

    st.title("Think Beyond.")
    st.title("Learn Without Limits.")

    st.write(
        "Discover a smarter way to learn, "
        "explore subjects and build your knowledge."
    )

    st.divider()

    st.header("Welcome to NOVA AI")

    st.caption("Your personal learning journey starts here.")

    name = st.text_input(
        "Enter your name",
        value=st.session_state.name,
        placeholder="Enter your name..."
    )

    st.session_state.name = name.strip()

    if name.strip():
        st.info(f"Welcome, {name.strip()}!")

    st.divider()

    st.header("Start Learning")

    subjects = [
        "Python",
        "C Programming",
        "Java",
        "Data Structures",
        "DBMS",
        "Artificial Intelligence",
        "Machine Learning",
        "Statistics",
        "Mathematics"
    ]

    st.session_state.subject = st.selectbox(
        "Choose your subject",
        subjects,
        index=(
            subjects.index(st.session_state.subject)
            if st.session_state.subject in subjects
            else 0
        )
    )

    if st.button(
        "✦ START LEARNING",
        use_container_width=True
    ):

        if not name.strip():
            st.warning("Please enter your name first.")

        else:
            st.session_state.page = "Workspace"
            st.rerun()


# ==========================================
# WORKSPACE - ORIGINAL DESIGN
# ==========================================

elif st.session_state.page == "Workspace":

    st.header(f"Welcome, {st.session_state.name}!")

    st.subheader(
        f"{st.session_state.subject} Workspace"
    )

    st.write("Choose your learning tool.")

    st.divider()

    col1, col2 = st.columns(2)

    with col1:
        with st.container(border=True):
            st.subheader("✦ AI Tutor")
            st.write("Understand concepts and clear your doubts.")

            if st.button(
                "OPEN AI TUTOR",
                key="open_tutor",
                use_container_width=True
            ):
                st.session_state.page = "AI Tutor"
                st.rerun()

    with col2:
        with st.container(border=True):
            st.subheader("▤ Knowledge Vault")
            st.write("Organize your study materials.")

            if st.button(
                "OPEN KNOWLEDGE VAULT",
                key="open_vault",
                use_container_width=True
            ):
                st.session_state.page = "Knowledge Vault"
                st.rerun()

    col3, col4 = st.columns(2)

    with col3:
        with st.container(border=True):
            st.subheader("✎ Notes Studio")
            st.write("Create and manage your study notes.")

            if st.button(
                "OPEN NOTES STUDIO",
                key="open_notes",
                use_container_width=True
            ):
                st.session_state.page = "Notes Studio"
                st.rerun()

    with col4:
        with st.container(border=True):
            st.subheader("◈ Quiz Lab")
            st.write("Practice and test your knowledge.")

            if st.button(
                "OPEN QUIZ LAB",
                key="open_quiz",
                use_container_width=True
            ):
                st.session_state.page = "Quiz Lab"
                st.rerun()

    st.divider()

    st.subheader("My Progress")

    st.metric(
        "Completed quiz attempts",
        len(st.session_state.quiz_history)
    )

    if st.session_state.quiz_history:

        average = sum(
            item["percentage"]
            for item in st.session_state.quiz_history
        ) / len(st.session_state.quiz_history)

        st.metric(
            "Average Quiz Score",
            f"{average:.0f}%"
        )

    if st.button("← BACK TO HOME"):
        st.session_state.page = "Home"
        st.rerun()


# ==========================================
# NOTES STUDIO - ORIGINAL
# ==========================================

elif st.session_state.page == "Notes Studio":

    st.header("✎ Notes Studio")

    st.caption("YOUR PERSONAL DIGITAL NOTEBOOK")

    st.write(
        "Create, edit and download your study notes."
    )

    st.divider()

    st.text_input(
        "Note title",
        key="note_title"
    )

    st.text_area(
        "Write your notes here",
        key="notes",
        height=350,
        placeholder="Start writing your study notes..."
    )

    col1, col2 = st.columns(2)

    with col1:

        if st.button(
            "SAVE NOTES",
            use_container_width=True
        ):
            st.success(
                "Notes retained in the current session."
            )

    with col2:

        st.download_button(
            "DOWNLOAD NOTES",
            data=(
                st.session_state.note_title
                + "\n\n"
                + st.session_state.notes
            ),
            file_name="NOVA_Study_Notes.txt",
            mime="text/plain",
            use_container_width=True
        )

    if st.button("CLEAR NOTES"):

        st.session_state.notes = ""
        st.rerun()

    st.divider()

    if st.button("← BACK TO WORKSPACE"):

        st.session_state.page = "Workspace"
        st.rerun()
        # ==========================================
# KNOWLEDGE VAULT
# ==========================================

elif st.session_state.page == "Knowledge Vault":

    st.header("▤ Knowledge Vault")
    st.caption("YOUR PERSONAL STUDY MATERIAL LIBRARY")

    st.write("Upload and organize your PDF study materials by subject.")

    st.divider()

    vault_subjects = [
        "Python", "C Programming", "Java", "Data Structures",
        "DBMS", "Artificial Intelligence", "Machine Learning",
        "Statistics", "Mathematics"
    ]

    st.subheader("Upload PDF Materials")

    upload_subject = st.selectbox(
        "Choose subject",
        vault_subjects,
        key="vault_subject"
    )

    uploaded_files = st.file_uploader(
        "Choose PDF files",
        type=["pdf"],
        accept_multiple_files=True
    )

    if st.button("ADD TO KNOWLEDGE VAULT", use_container_width=True):

        if not uploaded_files:
            st.warning("Please choose at least one PDF file.")

        else:
            added_count = 0

            for uploaded_file in uploaded_files:
                file_data = uploaded_file.getvalue()

                already_exists = any(
                    item["name"] == uploaded_file.name
                    and item["subject"] == upload_subject
                    for item in st.session_state.vault_files
                )

                if not already_exists:
                    st.session_state.vault_files.append({
                        "id": f"{uploaded_file.name}_{time.time_ns()}",
                        "name": uploaded_file.name,
                        "subject": upload_subject,
                        "data": file_data,
                        "size": len(file_data)
                    })
                    added_count += 1

            if added_count:
                st.success(f"{added_count} PDF file(s) added successfully.")
            else:
                st.info("Selected PDF files are already in your vault.")

    st.divider()
    st.subheader("My Study Documents")

    search_text = st.text_input(
        "Search documents",
        placeholder="Search by file name or subject..."
    )

    subject_filter = st.selectbox(
        "Filter by subject",
        ["All Subjects"] + vault_subjects
    )

    visible_files = [
        item for item in st.session_state.vault_files
        if (
            search_text.lower() in item["name"].lower()
            or search_text.lower() in item["subject"].lower()
        )
        and (
            subject_filter == "All Subjects"
            or item["subject"] == subject_filter
        )
    ]

    st.caption(f"{len(visible_files)} document(s) found")

    if not visible_files:
        st.info("Your Knowledge Vault is empty. Upload a PDF to get started.")

    for item in visible_files:
        with st.container(border=True):

            st.subheader(f"▤ {item['name']}")

            st.caption(
                f"Subject: {item['subject']} | "
                f"Size: {item['size'] / 1024:.1f} KB"
            )

            file_col1, file_col2, file_col3 = st.columns(3)

            with file_col1:
                st.download_button(
                    "DOWNLOAD PDF",
                    data=item["data"],
                    file_name=item["name"],
                    mime="application/pdf",
                    key=f"vault_download_{item['id']}",
                    use_container_width=True
                )

            with file_col2:
                if st.button(
                    "PREVIEW",
                    key=f"vault_preview_{item['id']}",
                    use_container_width=True
                ):
                    st.session_state.vault_preview_id = item["id"]
                    st.rerun()

            with file_col3:
                if st.button(
                    "DELETE",
                    key=f"vault_delete_{item['id']}",
                    use_container_width=True
                ):
                    st.session_state.vault_files = [
                        saved for saved in st.session_state.vault_files
                        if saved["id"] != item["id"]
                    ]

                    if st.session_state.vault_preview_id == item["id"]:
                        st.session_state.vault_preview_id = None

                    st.rerun()

    preview_file = next(
        (
            item for item in st.session_state.vault_files
            if item["id"] == st.session_state.vault_preview_id
        ),
        None
    )

    if preview_file:
        st.divider()
        st.subheader("PDF Preview")
        st.write(preview_file["name"])

        if hasattr(st, "pdf"):
            st.pdf(preview_file["data"])
        else:
            st.info(
                "PDF preview is not supported by this Streamlit version. "
                "Please use DOWNLOAD PDF."
            )

    st.caption(
        "PDFs are kept in the active app session only. "
        "They may be cleared when the session restarts."
    )

    st.divider()

    if st.button("← BACK TO WORKSPACE"):
        st.session_state.page = "Workspace"
        st.rerun()


# ==========================================
# QUIZ LAB - ORIGINAL
# ==========================================

elif st.session_state.page == "Quiz Lab":

    st.header("◈ Quiz Lab")
    st.caption("PRACTICE • LEARN • IMPROVE")

    st.write("Challenge yourself with subject-wise quizzes.")

    st.divider()

    timer_limits = {
        "Easy": 180,
        "Medium": 120,
        "Hard": 90
    }

    if not st.session_state.quiz_started:

        st.subheader("Configure Your Quiz")

        quiz_subject = st.selectbox(
            "Select Subject",
            list(quiz_bank.keys())
        )

        difficulty = st.select_slider(
            "Select Difficulty",
            options=["Easy", "Medium", "Hard"]
        )

        st.info(
            f"{difficulty} level | "
            f"{timer_limits[difficulty] // 60} minute(s) "
            f"{timer_limits[difficulty] % 60} seconds"
        )

        st.metric(
            "Available Questions",
            len(quiz_bank[quiz_subject][difficulty])
        )

        if st.button("START QUIZ →", use_container_width=True):

            st.session_state.quiz_subject = quiz_subject
            st.session_state.quiz_difficulty = difficulty
            st.session_state.quiz_started = True
            st.session_state.quiz_submitted = False

            st.session_state.quiz_deadline = (
                time.time() + timer_limits[difficulty]
            )

            st.session_state.quiz_attempt += 1
            st.rerun()

    elif st.session_state.quiz_started:

        subject = st.session_state.quiz_subject
        difficulty = st.session_state.quiz_difficulty

        questions = quiz_bank[subject][difficulty]
        attempt = st.session_state.quiz_attempt

        st.subheader(f"{subject} | {difficulty} Level")

        @st.fragment(run_every="1s")
        def quiz_timer():

            if st.session_state.quiz_submitted:
                return

            remaining = max(
                0,
                int(st.session_state.quiz_deadline - time.time())
            )

            minutes, seconds = divmod(remaining, 60)

            st.metric(
                "TIME REMAINING",
                f"{minutes:02d}:{seconds:02d}"
            )

            if remaining <= 0:
                st.session_state.quiz_submitted = True
                st.warning("Time is over! Your quiz has ended.")
                st.rerun()

        if not st.session_state.quiz_submitted:

            quiz_timer()

            st.info("Answer all questions before time runs out.")

            with st.form(key=f"quiz_form_{attempt}"):

                for i, question in enumerate(questions):

                    st.markdown(f"### Question {i + 1}")
                    st.write(question[0])

                    st.radio(
                        "Select your answer",
                        question[1],
                        index=None,
                        key=f"answer_{attempt}_{i}"
                    )

                    st.divider()

                submitted = st.form_submit_button(
                    "SUBMIT QUIZ",
                    use_container_width=True
                )

            if submitted:
                st.session_state.quiz_submitted = True
                st.rerun()

        else:

            score = 0

            for i, question in enumerate(questions):

                user_answer = st.session_state.get(
                    f"answer_{attempt}_{i}"
                )

                if user_answer == question[2]:
                    score += 1

            percentage = (score / len(questions)) * 100

            if not any(
                item["attempt"] == attempt
                for item in st.session_state.quiz_history
            ):
                st.session_state.quiz_history.append({
                    "attempt": attempt,
                    "subject": subject,
                    "difficulty": difficulty,
                    "score": score,
                    "total": len(questions),
                    "percentage": percentage
                })

            st.subheader("Your Quiz Result")

            c1, c2, c3 = st.columns(3)

            c1.metric("Total Questions", len(questions))
            c2.metric("Correct Answers", score)
            c3.metric("Percentage", f"{percentage:.0f}%")

            st.progress(int(percentage))

            if percentage == 100:
                st.success("Excellent! Perfect score!")
            elif percentage >= 60:
                st.success("Good work! Keep improving!")
            else:
                st.info("Keep practising. You can improve!")

            st.divider()
            st.subheader("Answer Review")

            for i, question in enumerate(questions):

                user_answer = st.session_state.get(
                    f"answer_{attempt}_{i}"
                )

                st.markdown(
                    f"**Question {i + 1}: {question[0]}**"
                )

                if user_answer == question[2]:
                    st.success(f"Correct answer: {question[2]}")
                else:
                    st.error(
                        f"Your answer: {user_answer or 'Not answered'}"
                    )
                    st.info(f"Correct answer: {question[2]}")

                st.caption(question[3])
                st.divider()

            if st.button("RETAKE QUIZ", use_container_width=True):
                st.session_state.quiz_started = False
                st.session_state.quiz_submitted = False
                st.rerun()

    st.divider()
    st.subheader("My Quiz History")

    if st.session_state.quiz_history:
        for item in reversed(st.session_state.quiz_history):
            st.write(
                f"**{item['subject']}** | "
                f"{item['difficulty']} | "
                f"{item['score']}/{item['total']} | "
                f"{item['percentage']:.0f}%"
            )
    else:
        st.caption("Your completed quizzes will appear here.")

    st.divider()

    if st.button("← BACK TO WORKSPACE"):
        st.session_state.quiz_started = False
        st.session_state.quiz_submitted = False
        st.session_state.page = "Workspace"
        st.rerun()
        # ==========================================
# AI TUTOR
# ==========================================

elif st.session_state.page == "AI Tutor":

    st.header("✦ NOVA AI Tutor")
    st.caption("YOUR PERSONAL AI LEARNING COMPANION")

    st.write(
        "Ask questions from any topic and learn with your local AI tutor."
    )

    st.divider()

    st.subheader("Choose Your Learning Mode")

    learning_mode = st.selectbox(
        "How do you want NOVA to explain?",
        list(learning_modes.keys())
    )

    st.caption(learning_modes[learning_mode])

    st.divider()

    st.subheader("Ask NOVA Anything")

    tutor_subject = st.selectbox(
        "Select Subject",
        [
            "General",
            "Python",
            "C Programming",
            "Java",
            "Data Structures",
            "DBMS",
            "Artificial Intelligence",
            "Machine Learning",
            "Statistics",
            "Mathematics"
        ],
        key="tutor_subject"
    )

    for message in st.session_state.tutor_history:

        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    user_question = st.chat_input(
        "Ask your question to NOVA..."
    )

    if user_question:

        st.session_state.tutor_history.append({
            "role": "user",
            "content": user_question
        })

        with st.chat_message("user"):
            st.markdown(user_question)

        with st.chat_message("assistant"):

            response_placeholder = st.empty()

            response_placeholder.markdown(
                "✦ NOVA is thinking..."
            )

            answer = ask_ollama(
                tutor_subject,
                learning_mode,
                user_question,
                st.session_state.tutor_history
            )

            response_placeholder.markdown(answer)

        st.session_state.tutor_history.append({
            "role": "assistant",
            "content": answer
        })

    st.divider()

    col1, col2 = st.columns(2)

    with col1:
        if st.button(
            "CLEAR CONVERSATION",
            use_container_width=True
        ):
            st.session_state.tutor_history = []
            st.rerun()

    with col2:
        if st.button(
            "← BACK TO WORKSPACE",
            use_container_width=True
        ):
            st.session_state.page = "Workspace"
            st.rerun()


# ==========================================
# FOOTER
# ==========================================

st.markdown(
    """
    <div style="
        text-align:center;
        padding:25px 10px;
        color:#9299A8;
        font-size:12px;
        letter-spacing:2px;
    ">
        NOVA ✦ AI
        <br>
        LEARN BEYOND LIMITS
        <br><br>
        YOUR KNOWLEDGE. YOUR FUTURE.
    </div>
    """,
    unsafe_allow_html=True
)