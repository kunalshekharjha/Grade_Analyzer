import pandas as pd
import matplotlib.pyplot as plt
import os

# --- SETUP: Handle Paths ---
base_dir = os.path.dirname(os.path.abspath(__file__))
data_dir = os.path.join(base_dir, '..', 'data')
output_dir = os.path.join(base_dir, '..', 'output')

# --- STEP 1: GENERATE DUMMY DATA ---
print("Initializing Data...")
raw_data = {
    'Student_ID': [101, 102, 103, 104, 105, 106],
    'Name': ['Aarav', 'Vihaan', 'Diya', 'Sai', 'Ananya', 'Rohan'],
    'Score': [85, 42, 38, 95, 29, 60]
}
df = pd.DataFrame(raw_data)
input_path = os.path.join(data_dir, 'student_scores.csv')
df.to_csv(input_path, index=False)
print(f"Dummy data created at: {input_path}")

# --- STEP 2: ANALYZE DATA ---
print("Analyzing Scores...")
df['Status'] = df['Score'].apply(lambda x: 'Pass' if x >= 40 else 'Fail')
average_score = df['Score'].mean()

# --- STEP 3: VISUALIZE DATA ---
print("Generating Graph...")
plt.figure(figsize=(8, 5))
colors = ['green' if x == 'Pass' else 'red' for x in df['Status']]
plt.bar(df['Name'], df['Score'], color=colors)
plt.axhline(y=40, color='blue', linestyle='--', label='Pass Mark (40)')
plt.title(f'Student Grades (Avg: {average_score:.1f})')
plt.ylabel('Score')
plt.legend()
graph_path = os.path.join(output_dir, 'performance_chart.png')
plt.savefig(graph_path)
print(f"Graph saved to: {graph_path}")

# --- STEP 4: EXPORT REPORT ---
report_path = os.path.join(output_dir, 'final_report.csv')
df.to_csv(report_path, index=False)
print(f"Report saved to: {report_path}")