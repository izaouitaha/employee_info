import pandas as pd
employee_df = pd.DataFrame({
    'Name': ['John', 'Mary', 'Bob', 'Sarah','Tom','Lisa'],
    'Department': ['IT', 'Marketing', 'sales', 'IT', 'finance','Marketing'],
    'Age': [30,40,25,35,45,28],
    'Gender': ['Male', 'Female','Male', 'Female','Male', 'Female'],
    'Salary': [50000, 60000, 45000, 55000, 70000, 55000],
    'Experience': [3, 7, 2, 5, 10, 4],
})
empo1 = employee_df.iloc[0:3]
empo2 =employee_df.loc[employee_df['Department'] == 'Marketing']
empo3 = employee_df.iloc[2:3]
empo4 = employee_df.iloc[0:4, 2:4]
empo5 = employee_df.loc[employee_df['Gender'] == 'Male', ['Salary', 'Experience']]
print(employee_df)
print(empo1)
print(empo2)
print(empo3)
print(empo4)
print(empo5)