import streamlit as st
import json

# Function to load activities
def load_activities():
    with open("daily_activities.json", "r") as file:
        activities = json.load(file)

    return activities

# Function to save activities
def save_activities(activities):
    with open("daily_activities.json", "w") as file:
        json.dump(activities, file, indent=4)

with open ("daily_activities.json","r",encoding="utf-8") as file:
    activities = json.load(file)

st.title("Daily Activity Planner")

st.subheader("Add New Activity")

# INPUTS

activity_name = st.text_input("Activity Name")
activity_date = st.date_input("Date")
activity_time = st.time_input("Time")
category = st.selectbox("Category",["Study","Work",
                                    "Personal","Exercise","Other"])

if st.button("Add Activity"):
    if activity_name.strip() == "":
        st.error("Please enter a name for the activity!")
    else:
        activities = load_activities()
        new_activity = {
            "id": len(activities) + 1,
            "activity": activity_name,
            "date": str(activity_date),
            "time": str(activity_time),
            "category": category,
            "completed": False
        }

    activities.append(new_activity)

    save_activities(activities)

    st.success("Activity Added Successfully!")

st.divider()

