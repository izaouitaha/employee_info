# 📊 Pandas DataFrame Selection Project

## 📖 Project Description

This project demonstrates basic **data manipulation using the Pandas library in Python**.
The goal is to practice selecting and filtering data from a DataFrame using **`iloc`** (index-based selection) and **`loc`** (label-based filtering).

## 🗂 Dataset

A DataFrame called **employee_df** was created to store information about employees in a company.

### Columns included in the dataset:

| Column     | Description                         |
| ---------- | ----------------------------------- |
| Name       | Employee name                       |
| Department | Department where the employee works |
| Age        | Employee age                        |
| Gender     | Employee gender                     |
| Salary     | Employee salary                     |
| Experience | Years of work experience            |

---

## ⚙️ Technologies Used

* Python
* Pandas

---

## 🧠 Tasks Implemented

### 1️⃣ Create the DataFrame

A DataFrame named **employee_df** was created using a dictionary containing employee information.

---

### 2️⃣ Select the First 3 Rows

Used **`iloc`** to retrieve the first three rows of the dataset.

Concept used:

* `iloc` → selection using **index positions**

---

### 3️⃣ Filter Marketing Department

Used **`loc`** to select employees where the **Department = Marketing**.

Concept used:

* `loc` → filtering using **labels and conditions**

---

### 4️⃣ Select Age and Gender for First 4 Employees

Used **`iloc`** to select:

* Rows: first 4 employees
* Columns: **Age** and **Gender**

---

### 5️⃣ Select Salary and Experience for Male Employees

Used **`loc`** to filter employees where **Gender = Male**, and display only:

* Salary
* Experience

---

## 📚 Key Concepts Learned

* Creating DataFrames with Pandas
* Data selection with **`iloc`**
* Data filtering with **`loc`**
* Selecting specific rows and columns
* Basic DataFrame manipulation

---

## 👨‍💻 Author

**Taha**

Python & Data Science learner.
