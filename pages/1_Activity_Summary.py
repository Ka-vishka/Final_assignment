import streamlit as st
import json
import matplotlib.pyplot as plt

st.title("Activity Summary")

# Reading the jason file
with open("daily_activities.json","r",encoding="utf-8") as file:
    activities = json.load(file)

total = len(activities)

completed = 0
pending = 0

for activity in activities:
    if activity["completed"]:
        completed +=1
    else:
        pending +=1

st.subheader("My Progress")

col1,col2,col3 = st.columns(3)

col1.metric("Total Activities",total)
col2.metric("Completed",completed)
col3.metric("Pending",pending)

st.divider()

st.subheader("Completed versus Pending")

labels = ["Completed","Pending"]

values = [completed,pending]

fig,ax = plt.subplots()

ax.bar(labels,values)

ax.set_ylabel("Number of Activities")

ax.set_title("Activity Progress")

st.pyplot(fig)

st.divider()



