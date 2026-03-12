display(yearly_trends_df)
# Step 1: Import Libraries
import pandas as pd
import matplotlib.pyplot as plt

# Step 2: Create Initial Sample Dataset
data = {
    'PatientID': [1001, 1002, 1003, 1004],
    'Name': ['John Doe','Jane Smith','Bob Lee','Mary Johnson'],
    'Age': [68, 72, 65, 70],
    'Gender': ['Male','Female','Male','Female'],
    'Year': [2026, 2026, 2026, 2026],
    'Diseases': ['Diabetes,Hypertension','Arthritis','Heart Disease','Diabetes,Arthritis'],
    'Medications': ['Metformin,Amlodipine','Ibuprofen','Atorvastatin','Metformin,Ibuprofen']
}

df = pd.DataFrame(data)
print("=== Initial Patient Data ===")
display(df)

# Step 3: Function to Add or Update Yearly Data
def add_yearly_data(patient_id, year, diseases, medications):
    global df
    if patient_id in df['PatientID'].values:
        # Update existing patient
        df.loc[df['PatientID'] == patient_id, 'Year'] = year
        df.loc[df['PatientID'] == patient_id, 'Diseases'] = diseases
        df.loc[df['PatientID'] == patient_id, 'Medications'] = medications
    else:
        # Add new patient
        new_data = {
            'PatientID': patient_id,
            'Name': f'Patient{patient_id}',
            'Age': 65,
            'Gender': 'Unknown',
            'Year': year,
            'Diseases': diseases,
            'Medications': medications
        }
        df = pd.concat([df, pd.DataFrame([new_data])], ignore_index=True)

# Step 4: Update/Add New Yearly Records
add_yearly_data(1001, 2027, 'Diabetes,Hypertension,Heart Disease','Metformin,Amlodipine,Atorvastatin')
add_yearly_data(1005, 2027, 'Hypertension','Amlodipine')

print("=== Updated Patient Data ===")
display(df)

# Step 5: Analyze Most Common Diseases
all_diseases = df['Diseases'].str.split(',', expand=True).stack()
disease_counts = all_diseases.value_counts()

print("=== Most Common Diseases ===")
print(disease_counts)

# Bar Chart of Most Common Diseases using Matplotlib
plt.figure(figsize=(8,5))
plt.barh(disease_counts.index, disease_counts.values, color='skyblue')
plt.title('Most Common Diseases Among Elderly')
plt.xlabel('Number of Cases')
plt.ylabel('Disease')
plt.show()

# Step 6: Analyze Yearly Disease Trends
df_yearly = df.copy()
df_yearly = df_yearly.assign(DiseaseList=df['Diseases'].str.split(','))

yearly_trends = {}
for year in df_yearly['Year'].unique():
    diseases = df_yearly[df_yearly['Year']==year]['DiseaseList'].sum()
    yearly_trends[year] = pd.Series(diseases).value_counts()

yearly_trends_df = pd.DataFrame(yearly_trends).fillna(0)
print("=== Yearly Disease Trends ===")
# Line Chart of Yearly Trends using Matplotlib
plt.figure(figsize=(10,6))
for disease in yearly_trends_df.index:
    plt.plot(yearly_trends_df.columns, yearly_trends_df.loc[disease], marker='o', label=disease)

plt.title('Yearly Disease Trends in Elderly Patients')
plt.xlabel('Year')
plt.ylabel('Number of Patients')
plt.legend()
plt.grid(True)
plt.show()
