import pandas as pd
import numpy as np

np.random.seed(42)

rows = 5000

categories = [
    "Network",
    "Database",
    "Software",
    "Hardware",
    "Security"
]

priorities = [
    "Low",
    "Medium",
    "High"
]

data = []

for _ in range(rows):

    category = np.random.choice(categories)

    priority = np.random.choice(priorities)

    response_time = np.random.randint(5, 120)

    resolution_time = np.random.randint(30, 600)

    affected_users = np.random.randint(1, 5000)

    score = 0

    if priority == "High":
        score += 3

    if affected_users > 1000:
        score += 2

    if resolution_time > 300:
        score += 2

    if category in ["Database", "Security"]:
        score += 2

    critical = 1 if score >= 5 else 0

    data.append([
        category,
        priority,
        response_time,
        resolution_time,
        affected_users,
        critical
    ])

df = pd.DataFrame(
    data,
    columns=[
        "Category",
        "Priority",
        "Response_Time",
        "Resolution_Time",
        "Affected_Users",
        "Critical"
    ]
)

df.to_csv("incident_data.csv", index=False)

print("Dataset Created Successfully!")