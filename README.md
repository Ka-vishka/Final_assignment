# Daily Activity Planner

## Project Overview
Daily Activity Planner is a Python application built with Streamlit. It allows users to add, view, complete, and delete daily activities. It also provides a summary of completed and pending activities.

## Features
- Add activities with a date, time, and category.
- View all saved activities.
- Mark activities as completed.
- Delete activities.
- View activity progress in a bar chart.

## Technologies Used
- **Python** – Main programming language.
- **Streamlit** – Creates the user interface.
- **JSON** – Stores activity data.
- **Matplotlib** – Displays the activity summary chart.

## Project Structure
```text
DailyActivityPlanner/
│
├── homepage.py
├── daily_activities.json
├── requirements.txt
├── README.md
│
└── pages/
    └── Activity_Summary.py
```

## Installation and Usage

1. Clone or download the repository.
2. Open the project folder in PyCharm.
3. Create and activate a virtual environment.
4. Install the required packages:

```bash
pip install -r requirements.txt
```

5. Run the application:

```bash
python -m streamlit run homepage.py
```

6. Open the displayed local URL in your browser.

## Data Storage
Activity information is stored in `daily_activities.json`. Both application pages use this file to access the same activity data.

## AI Use
ChatGPT was used to help understand Streamlit concepts and develop parts of the application. It also helped with implementing the two-column layout containing the **Mark Completed** and **Delete** buttons.

## Author
Kavishka Karunapala

Developed as part of the Software Development Tools and Introduction to Programming courses.
