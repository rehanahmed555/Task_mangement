import streamlit as st
import pandas as pd

# Initialize session state for tasks
if "tasks" not in st.session_state:
    st.session_state.tasks = []

st.title("📝 Task Management App")

# --- Add New Task ---
st.subheader("Add New Task")
task_name = st.text_input("Task Name")
task_status = st.selectbox("Status", ["Pending", "In Progress", "Completed"])

if st.button("Add Task"):
    if task_name:
        st.session_state.tasks.append({"Task": task_name, "Status": task_status})
        st.success(f"Task '{task_name}' added!")
    else:
        st.error("Please enter a task name.")

# --- Display Tasks ---
st.subheader("Your Tasks")

if st.session_state.tasks:
    df = pd.DataFrame(st.session_state.tasks)
    st.dataframe(df)


    st.subheader("Manage Tasks")
    task_options = [f"{i + 1}. {t['Task']}" for i, t in enumerate(st.session_state.tasks)]
    selected_task = st.selectbox("Select Task", task_options)

    new_status = st.selectbox("Update Status", ["Pending", "In Progress", "Completed"])

    col1, col2 = st.columns(2)
    with col1:
        if st.button("Update Status"):
            index = task_options.index(selected_task)
            st.session_state.tasks[index]["Status"] = new_status
            st.success("Task status updated!")

    with col2:
        if st.button("Delete Task"):
            index = task_options.index(selected_task)
            deleted_task = st.session_state.tasks.pop(index)
            st.success(f"Task '{deleted_task['Task']}' deleted!")
else:
    st.info("No tasks added yet.")