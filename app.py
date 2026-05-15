import streamlit as st
import pandas as pd

from database import (
    create_table,
    add_user,
    login_user,
    insert_student,
    get_all_students,
    get_student_by_id,
    update_student,
    delete_student
)

# ------------------ Setup ------------------
create_table()

# حسابات تجريبية
add_user("admin", "1234", "admin")
add_user("student1", "1234", "student")

# ------------------ CSS تصميم ------------------
st.markdown("""
    <style>
        .main {
            background-color: #f5f7fb;
        }

        .title {
            font-size: 32px;
            font-weight: bold;
            color: #2c3e50;
            margin-bottom: 20px;
        }

        .card {
            background-color: white;
            padding: 20px;
            border-radius: 12px;
            box-shadow: 0px 4px 12px rgba(0,0,0,0.08);
            margin-bottom: 15px;
        }

        .stButton>button {
            background-color: #4a90e2;
            color: white;
            border-radius: 8px;
            padding: 6px 14px;
        }

        .stButton>button:hover {
            background-color: #357ABD;
        }
    </style>
""", unsafe_allow_html=True)

# ------------------ Title ------------------
st.markdown("<div class='title'>🎓 University Student Management System</div>", unsafe_allow_html=True)

# ------------------ Session ------------------
if "user" not in st.session_state:
    st.session_state.user = None

# ------------------ Login ------------------
if st.session_state.user is None:

    st.markdown("<div class='card'><h3>🔐 Login</h3></div>", unsafe_allow_html=True)

    username = st.text_input("Username")
    password = st.text_input("Password", type="password")

    if st.button("Login"):
        user = login_user(username, password)

        if user:
            st.session_state.user = user
            st.success("Login successful!")
        else:
            st.error("Wrong credentials")

# ------------------ Dashboard ------------------
else:
    role = st.session_state.user[3]
    username = st.session_state.user[1]

    st.write(f"👋 Welcome {username} ({role})")

    # ================= ADMIN =================
    if role == "admin":

        st.markdown("<div class='card'><h3>👩‍🏫 Admin Dashboard</h3></div>", unsafe_allow_html=True)

        # ➕ Add Student
        st.markdown("### ➕ Add Student")

        student_id = st.text_input("Student ID")
        name = st.text_input("Student Name")

        math = st.number_input("Math", 0, 100)
        science = st.number_input("Science", 0, 100)
        english = st.number_input("English", 0, 100)

        if st.button("Add Student"):
            insert_student(student_id, name, math, science, english)
            st.success("Student added!")

        # 🔎 Search
        st.markdown("<div class='card'><h3>🔎 Search Student</h3></div>", unsafe_allow_html=True)

        search_id = st.text_input("Enter Student ID")

        if st.button("Search"):

            student = get_student_by_id(search_id)

            if student:
                st.session_state["student_found"] = student
                st.success("Student found!")
            else:
                st.error("Not found")

        # ---------------- Student Card ----------------
        if "student_found" in st.session_state:

            student = st.session_state["student_found"]

            st.markdown("<div class='card'><h3>📋 Student Details</h3></div>", unsafe_allow_html=True)

            st.write("ID:", student[1])
            st.write("Name:", student[2])

            new_math = st.number_input("Math", 0, 100, value=student[3])
            new_science = st.number_input("Science", 0, 100, value=student[4])
            new_english = st.number_input("English", 0, 100, value=student[5])

            col1, col2 = st.columns(2)

            with col1:
                if st.button("Update"):
                    update_student(student[1], new_math, new_science, new_english)
                    st.success("Updated!")

            with col2:
                if st.button("Delete"):
                    delete_student(student[1])
                    st.warning("Deleted")
                    del st.session_state["student_found"]

        # 📊 Table
        st.markdown("<div class='card'><h3>📊 All Students</h3></div>", unsafe_allow_html=True)

        data = get_all_students()

        if data:
            df = pd.DataFrame(
                data,
                columns=["ID", "Student_ID", "Name", "Math", "Science", "English", "UserID"]
            )

            df["Average"] = df[["Math", "Science", "English"]].mean(axis=1)

            st.dataframe(df, use_container_width=True)

    # ================= STUDENT =================
    elif role == "student":

        st.markdown("<div class='card'><h3>📊 My Grades</h3></div>", unsafe_allow_html=True)

        data = get_all_students()

        df = pd.DataFrame(
            data,
            columns=["ID", "Student_ID", "Name", "Math", "Science", "English", "UserID"]
        )

        my_data = df[df["Student_ID"] == username]

        if not my_data.empty:
            my_data["Average"] = my_data[["Math", "Science", "English"]].mean(axis=1)
            st.dataframe(my_data, use_container_width=True)
        else:
            st.info("No data found")

    # Logout
    if st.button("Logout"):
        st.session_state.user = None
        st.rerun()