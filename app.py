import streamlit as st
import pandas as pd

# ---------------------------
# Allocation Function
# ---------------------------
def run_allocation():
    students = pd.read_csv("students.csv")
    seats = pd.read_csv("seat.csv")
    preferences = pd.read_csv("preference.csv")

    seat_data = seats.copy()
    students_sorted = students.sort_values(by="Rank")

    caste_map = {
        "SC": "SC",
        "ST": "ST",
        "BC": "BC",
        "OC": "OC",
        "Minority": "Minority"
    }

    allocations = []

    for _, student in students_sorted.iterrows():
        uid = student["UniqueID"]
        caste = student["Caste"]
        gender = student["Gender"]
        allocated = False

        prefs = preferences[preferences["UniqueID"] == uid].sort_values(by="PrefNumber")
        pref_count = len(prefs)

        for _, pref in prefs.iterrows():
            col_id = pref["CollegeID"]
            pref_number = pref["PrefNumber"]

            if col_id not in seat_data["CollegeID"].values:
                continue

            if caste in caste_map and caste_map[caste] in seat_data.columns:
                seat_col = caste_map[caste]
                available_seats = seat_data.loc[seat_data["CollegeID"] == col_id, seat_col].values[0]

                if available_seats > 0:
                    institution_name = seat_data.loc[seat_data["CollegeID"] == col_id, "Institution"].values[0]

                    allocations.append({
                        "CollegeID": col_id,
                        "UniqueID": uid,
                        "Rank": student["Rank"],
                        "Caste": caste,
                        "Institution": institution_name,
                        "Gender": gender,
                        "PreferenceCount": pref_count,
                        "AllocatedPrefNumber": pref_number
                    })

                    seat_data.loc[seat_data["CollegeID"] == col_id, seat_col] -= 1
                    seat_data.loc[seat_data["CollegeID"] == col_id, "TOTAL No. of students admitted"] += 1

                    allocated = True
                    break

        if not allocated:
            allocations.append({
                "CollegeID": None,
                "UniqueID": uid,
                "Rank": student["Rank"],
                "Caste": caste,
                "Institution": "Visit for 2nd Phase",
                "Gender": gender,
                "PreferenceCount": pref_count,
                "AllocatedPrefNumber": "Not Allocated"
            })

    return pd.DataFrame(allocations)

# ---------------------------
# Streamlit UI
# ---------------------------
st.set_page_config(page_title="Seat Allocation System", layout="centered")

st.title("🎓 Seat Allocation System")

# Run allocation once
final_allocation = run_allocation()

# Search box
unique_id = st.text_input("Enter UniqueID to search:")

if st.button("Search"):
    if unique_id.strip() == "":
        st.warning("Please enter a UniqueID.")
    else:
        try:
            if unique_id.isdigit():
                unique_id = int(unique_id)

            result = final_allocation[final_allocation["UniqueID"] == unique_id]

            if result.empty:
                st.error(f"No record found for UniqueID {unique_id}")
            else:
                st.success(f"Allocation details for UniqueID {unique_id}:")
                st.dataframe(result)
        except Exception as e:
            st.error(f"Error: {e}")

# Show preview of all results
with st.expander("📋 View Full Allocation Table"):
    st.dataframe(final_allocation)

# ---------------------------
# Download Button
# ---------------------------
st.download_button(
    label="📥 Download Full Allocation CSV",
    data=final_allocation.to_csv(index=False).encode("utf-8"),
    file_name="seat_allocation_results.csv",
    mime="text/csv"
)
