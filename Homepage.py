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

# Displaying the main heading and the smaller heading of the app
st.title("Daily Activity Planner")
st.subheader("Add New Activity")

# Allowing the user to enter new activities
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

st.subheader("My Activities")

activities = load_activities()

if len(activities) == 0:
    st.info("No activities available currently!")

else:
    for activity in activities:
        st.write(activity["activity"])
        st.write("Date:",activity["date"])
        st.write("Time:",activity["time"])
        st.write("Category:",activity["category"])

        # Checking activity completion status
        if activity["completed"]:
            st.success("Completed")
        else:
            st.warning("Pending")

        # Creating 2 columns
        col1, col2 = st.columns(2)

        with col1:

            if not activity["completed"]:

                if st.button("Mark Completed", key="complete_" + str(activity["id"])):

                    for item in activities:
                        if item["id"] == activity["id"]:item["completed"] = True

                    save_activities(activities)
                    st.rerun()

        with col2:
            if st.button("Delete", key="delete_" + str(activity["id"])):
                new_activities = []
                for item in activities:
                    if item["id"] != activity["id"]:
                        new_activities.append(item)
                save_activities(new_activities)
                st.rerun()

