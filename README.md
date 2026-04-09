# 🎓 Seat Allocation System

## 🚀 Overview

This project is a **Seat Allocation System** built using **Streamlit and Python**. It automates the process of allocating seats to students based on:

* Rank
* Caste category
* Preferences (college choices)
* Seat availability

The system simulates a **real-world counselling process** used in admissions.

---

## 🎯 Features

* 📊 Rank-based seat allocation
* 🏫 College preference handling
* 🧑‍🎓 Category-wise (SC/ST/BC/OC/Minority) allocation
* 🔍 Search allocation using Unique ID
* 📋 View full allocation table
* 📥 Download results as CSV
* ⚡ Fast and automated allocation

---

## 🛠️ Tech Stack

* **Frontend:** Streamlit
* **Backend:** Python
* **Libraries:**

  * Pandas
  * Streamlit

---

## 📂 Project Structure

```
Seat-Allocation-System/
│
├── app.py                # Main Streamlit app
├── students.csv          # Student data (Rank, Caste, Gender)
├── seat.csv              # Seat availability per college
├── preference.csv        # Student preferences
├── requirements.txt      # Dependencies
└── README.md
```

---

## ⚙️ Installation & Setup

### 1️⃣ Clone Repository

```
git clone https://github.com/Ravikiran234/Seat-Allocation-System.git
cd Seat-Allocation-System
```

---

### 2️⃣ Install Dependencies

```
pip install -r requirements.txt
```

---

### 3️⃣ Run Application

```
streamlit run app.py
```

---

## 📊 How It Works

1. Load datasets:

   * Students
   * Seat matrix
   * Preferences

2. Sort students by **Rank (ascending)**

3. For each student:

   * Check preferences one by one
   * Match caste category with seat availability
   * Allocate seat if available

4. If no seat found:

   * Mark as **"Visit for 2nd Phase"**

---

## 🔍 Usage

* Enter **UniqueID** in search box
* Click **Search**
* View:

  * Allocated college
  * Preference number
  * Rank and category

---

## 📥 Output

* Allocation table displayed in UI
* Download full results as CSV

---

## ⚠️ Limitations

* Works on static CSV data
* No real-time database integration
* No multiple round allocation (only single phase)

---

## 🚀 Future Enhancements

* Multi-round counselling system
* Web-based login system
* Database integration (MongoDB/MySQL)
* Reservation sub-categories
* Branch/stream allocation

---

## 📌 Use Cases

* College admission simulation
* Government counselling systems
* Academic projects
* Data structure & algorithm practice

---

## 👨‍💻 Author

**Ravikiran Reddy**

* CSE Student
* Interested in Software Development & Data Systems

---

## 📄 License

This project is for **educational purposes only**

---

## ⭐ Support

If you like this project:

* ⭐ Star the repository
* 🍴 Fork it
* 📢 Share with others

---
