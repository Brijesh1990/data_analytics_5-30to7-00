
import mysql.connector
from mysql.connector import Error
import pandas as pd
import matplotlib.pyplot as plt

from datetime import date, datetime, timedelta
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.utils import get_column_letter


# ==========================================================
# HOSPITAL PATIENT MANAGEMENT SYSTEM
# Python + MySQL + Pandas + Matplotlib + OpenPyXL
# ==========================================================

DB_NAME = "hospital_management_db"

# ----------------------------------------------------------
# 1. DATABASE CONNECTION
# ----------------------------------------------------------

def connect_database():

    try:
        # Connect to MySQL server
        con = mysql.connector.connect(
            host="localhost",
            user="root",
            password="admin",
            port=3306
        )

        cursor = con.cursor()

        # Create database automatically
        cursor.execute(
            f"CREATE DATABASE IF NOT EXISTS {DB_NAME}"
        )

        cursor.close()
        con.close()

        # Connect to selected database
        con = mysql.connector.connect(
            host="localhost",
            user="root",
            password="admin",
            database=DB_NAME,
            port=3306
        )

        cursor = con.cursor()

        # Create patients table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS patients (
                patient_id INT AUTO_INCREMENT PRIMARY KEY,
                name VARCHAR(100) NOT NULL,
                age INT NOT NULL,
                contact VARCHAR(15) NOT NULL,
                disease VARCHAR(150) NOT NULL,
                doctor_name VARCHAR(100) NOT NULL
            )
        """)

        # Create appointments table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS appointments (
                appointment_id INT AUTO_INCREMENT PRIMARY KEY,
                patient_id INT NOT NULL,
                appointment_date DATE NOT NULL,
                appointment_time TIME NOT NULL,
                reason VARCHAR(200),
                status ENUM(
                    'Scheduled',
                    'Completed',
                    'Cancelled'
                ) DEFAULT 'Scheduled',

                FOREIGN KEY (patient_id)
                REFERENCES patients(patient_id)
            )
        """)

        con.commit()
        cursor.close()

        print("Database Connected Successfully!")

        return con

    except Error as e:

        print("Database Connection Error:", e)
        return None


conn = connect_database()


# ----------------------------------------------------------
# 2. SAMPLE DATA GENERATION
# ----------------------------------------------------------

def generate_sample_data():

    if conn is None:
        return

    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(*) FROM patients")

    total = cursor.fetchone()[0]

    if total == 0:

        patients = [
            ("Rahul Sharma", 28, "9876543210",
             "Fever", "Dr. Amit Patel"),

            ("Priya Shah", 35, "9876543211",
             "Diabetes", "Dr. Neha Mehta"),

            ("Amit Kumar", 45, "9876543212",
             "Blood Pressure", "Dr. Raj Desai"),

            ("Sneha Patel", 22, "9876543213",
             "Migraine", "Dr. Neha Mehta"),

            ("Karan Joshi", 50, "9876543214",
             "Heart Problem", "Dr. Amit Patel"),

            ("Pooja Mehta", 30, "9876543215",
             "Thyroid", "Dr. Riya Shah"),

            ("Vishal Shah", 40, "9876543216",
             "Back Pain", "Dr. Raj Desai"),

            ("Anjali Patel", 26, "9876543217",
             "Allergy", "Dr. Neha Mehta")
        ]

        cursor.executemany("""
            INSERT INTO patients
            (name, age, contact, disease, doctor_name)
            VALUES (%s, %s, %s, %s, %s)
        """, patients)

        conn.commit()

        # Fetch patient IDs
        cursor.execute("""
            SELECT patient_id FROM patients
            ORDER BY patient_id
        """)

        patient_ids = [
            row[0] for row in cursor.fetchall()
        ]

        today = date.today()

        appointments = [
            (
                patient_ids[0],
                today,
                "09:30:00",
                "General Checkup",
                "Scheduled"
            ),
            (
                patient_ids[1],
                today,
                "10:30:00",
                "Diabetes Checkup",
                "Scheduled"
            ),
            (
                patient_ids[2],
                today - timedelta(days=2),
                "11:00:00",
                "Blood Pressure Checkup",
                "Completed"
            ),
            (
                patient_ids[3],
                today + timedelta(days=1),
                "12:00:00",
                "Migraine Consultation",
                "Scheduled"
            ),
            (
                patient_ids[4],
                today - timedelta(days=1),
                "14:00:00",
                "Heart Checkup",
                "Cancelled"
            ),
            (
                patient_ids[5],
                today + timedelta(days=2),
                "15:00:00",
                "Thyroid Consultation",
                "Scheduled"
            ),
            (
                patient_ids[6],
                today - timedelta(days=3),
                "16:00:00",
                "Back Pain Checkup",
                "Completed"
            ),
            (
                patient_ids[7],
                today,
                "17:00:00",
                "Allergy Consultation",
                "Scheduled"
            )
        ]

        cursor.executemany("""
            INSERT INTO appointments
            (
                patient_id,
                appointment_date,
                appointment_time,
                reason,
                status
            )
            VALUES (%s, %s, %s, %s, %s)
        """, appointments)

        conn.commit()

        print("Sample Patients Generated Successfully!")
        print("Sample Appointments Generated Successfully!")

    cursor.close()


# ----------------------------------------------------------
# 3. ADD PATIENT
# ----------------------------------------------------------

def add_patient():

    print("\n========== ADD NEW PATIENT ==========")

    name = input("Enter Patient Name: ").strip()

    try:
        age = int(input("Enter Patient Age: "))
    except ValueError:
        print("Age must be a number!")
        return

    contact = input("Enter Contact Number: ").strip()
    disease = input("Enter Disease: ").strip()
    doctor = input("Enter Doctor Name: ").strip()

    if not name or not contact or not disease or not doctor:
        print("All fields are required!")
        return

    if age <= 0 or age > 120:
        print("Please enter a valid age!")
        return

    if not contact.isdigit() or not (7 <= len(contact) <= 15):
        print("Enter a valid contact number!")
        return

    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO patients
        (name, age, contact, disease, doctor_name)
        VALUES (%s, %s, %s, %s, %s)
    """, (name, age, contact, disease, doctor))

    conn.commit()

    print("Patient Added Successfully!")
    print("Patient ID:", cursor.lastrowid)

    cursor.close()


# ----------------------------------------------------------
# 4. DISPLAY ALL PATIENTS
# ----------------------------------------------------------

def display_patients():

    print("\n========== ALL PATIENT RECORDS ==========")

    cursor = conn.cursor(dictionary=True)

    cursor.execute("""
        SELECT * FROM patients
        ORDER BY patient_id
    """)

    records = cursor.fetchall()

    if records:

        df = pd.DataFrame(records)

        print(df.to_string(index=False))

    else:

        print("No Patient Records Found!")

    cursor.close()


# ----------------------------------------------------------
# 5. SEARCH PATIENT
# ----------------------------------------------------------

def search_patient():

    print("\n========== SEARCH PATIENT ==========")

    keyword = input(
        "Enter Patient ID or Patient Name: "
    ).strip()

    cursor = conn.cursor(dictionary=True)

    if keyword.isdigit():

        cursor.execute("""
            SELECT * FROM patients
            WHERE patient_id = %s
        """, (int(keyword),))

    else:

        cursor.execute("""
            SELECT * FROM patients
            WHERE name LIKE %s
        """, (f"%{keyword}%",))

    records = cursor.fetchall()

    if records:

        print(pd.DataFrame(records).to_string(index=False))

    else:

        print("Patient Not Found!")

    cursor.close()


# ----------------------------------------------------------
# 6. UPDATE PATIENT
# ----------------------------------------------------------

def update_patient():

    print("\n========== UPDATE PATIENT ==========")

    try:
        patient_id = int(input("Enter Patient ID: "))
    except ValueError:
        print("Invalid Patient ID!")
        return

    cursor = conn.cursor(dictionary=True)

    cursor.execute("""
        SELECT * FROM patients
        WHERE patient_id = %s
    """, (patient_id,))

    patient = cursor.fetchone()

    if not patient:

        print("Patient Not Found!")
        cursor.close()
        return

    print("\nCurrent Patient Details:")
    print(patient)

    name = input("Enter New Name: ").strip()
    age_input = input("Enter New Age: ").strip()
    contact = input("Enter New Contact: ").strip()
    disease = input("Enter New Disease: ").strip()
    doctor = input("Enter New Doctor Name: ").strip()

    try:
        age = int(age_input) if age_input else patient["age"]
    except ValueError:
        print("Invalid Age!")
        cursor.close()
        return

    if age <= 0 or age > 120:
        print("Invalid Age!")
        cursor.close()
        return

    name = name if name else patient["name"]
    contact = contact if contact else patient["contact"]
    disease = disease if disease else patient["disease"]
    doctor = doctor if doctor else patient["doctor_name"]

    if not contact.isdigit() or not (7 <= len(contact) <= 15):
        print("Invalid Contact Number!")
        cursor.close()
        return

    cursor.execute("""
        UPDATE patients
        SET name=%s,
            age=%s,
            contact=%s,
            disease=%s,
            doctor_name=%s
        WHERE patient_id=%s
    """, (
        name,
        age,
        contact,
        disease,
        doctor,
        patient_id
    ))

    conn.commit()

    print("Patient Updated Successfully!")

    cursor.close()


# ----------------------------------------------------------
# 7. DELETE PATIENT
# ----------------------------------------------------------

def delete_patient():

    print("\n========== DELETE PATIENT ==========")

    try:
        patient_id = int(input("Enter Patient ID: "))
    except ValueError:
        print("Invalid Patient ID!")
        return

    cursor = conn.cursor()

    # Check appointment history
    cursor.execute("""
        SELECT COUNT(*)
        FROM appointments
        WHERE patient_id = %s
    """, (patient_id,))

    total = cursor.fetchone()[0]

    if total > 0:

        print(
            "Cannot delete patient because appointment "
            "history exists!"
        )

        cursor.close()
        return

    cursor.execute("""
        DELETE FROM patients
        WHERE patient_id = %s
    """, (patient_id,))

    conn.commit()

    if cursor.rowcount > 0:
        print("Patient Deleted Successfully!")
    else:
        print("Patient Not Found!")

    cursor.close()


# ----------------------------------------------------------
# 8. BOOK PATIENT APPOINTMENT
# ----------------------------------------------------------

def book_appointment():

    print("\n========== BOOK APPOINTMENT ==========")

    try:
        patient_id = int(input("Enter Patient ID: "))
    except ValueError:
        print("Invalid Patient ID!")
        return

    cursor = conn.cursor()

    # Check patient
    cursor.execute("""
        SELECT name, doctor_name
        FROM patients
        WHERE patient_id = %s
    """, (patient_id,))

    patient = cursor.fetchone()

    if not patient:

        print("Patient Not Found!")
        cursor.close()
        return

    print("Patient Name:", patient[0])
    print("Assigned Doctor:", patient[1])

    # Appointment date
    date_input = input(
        "Enter Appointment Date (YYYY-MM-DD): "
    ).strip()

    try:
        appointment_date = datetime.strptime(
            date_input, "%Y-%m-%d"
        ).date()

    except ValueError:
        print("Invalid Date Format!")
        cursor.close()
        return

    if appointment_date < date.today():

        print("Past appointment dates are not allowed!")
        cursor.close()
        return

    # Appointment time
    time_input = input(
        "Enter Appointment Time (HH:MM): "
    ).strip()

    try:
        appointment_time = datetime.strptime(
            time_input, "%H:%M"
        ).time()

    except ValueError:
        print("Invalid Time! Use HH:MM format.")
        cursor.close()
        return

    reason = input(
        "Enter Appointment Reason: "
    ).strip()

    if not reason:
        print("Appointment reason is required!")
        cursor.close()
        return

    # Insert appointment
    cursor.execute("""
        INSERT INTO appointments
        (
            patient_id,
            appointment_date,
            appointment_time,
            reason,
            status
        )
        VALUES (%s, %s, %s, %s, 'Scheduled')
    """, (
        patient_id,
        appointment_date,
        appointment_time,
        reason
    ))

    conn.commit()

    print("\nAppointment Booked Successfully!")
    print("Appointment ID:", cursor.lastrowid)
    print("Patient Name:", patient[0])
    print("Doctor Name:", patient[1])
    print("Appointment Date:", appointment_date)
    print("Appointment Time:", appointment_time)

    cursor.close()


# ----------------------------------------------------------
# 9. DISPLAY ALL APPOINTMENTS
# ----------------------------------------------------------

def display_appointments():

    print("\n========== ALL APPOINTMENTS ==========")

    cursor = conn.cursor(dictionary=True)

    cursor.execute("""
        SELECT
            a.appointment_id,
            p.patient_id,
            p.name AS patient_name,
            p.contact,
            p.disease,
            p.doctor_name,
            a.appointment_date,
            a.appointment_time,
            a.reason,
            a.status
        FROM appointments a
        INNER JOIN patients p
        ON a.patient_id = p.patient_id
        ORDER BY a.appointment_date DESC,
                 a.appointment_time
    """)

    records = cursor.fetchall()

    if records:

        print(pd.DataFrame(records).to_string(index=False))

    else:

        print("No Appointments Found!")

    cursor.close()


# ----------------------------------------------------------
# 10. UPDATE APPOINTMENT
# ----------------------------------------------------------

def update_appointment():

    print("\n========== UPDATE APPOINTMENT ==========")

    try:
        appointment_id = int(
            input("Enter Appointment ID: ")
        )
    except ValueError:
        print("Invalid Appointment ID!")
        return

    cursor = conn.cursor(dictionary=True)

    cursor.execute("""
        SELECT * FROM appointments
        WHERE appointment_id = %s
    """, (appointment_id,))

    appointment = cursor.fetchone()

    if not appointment:

        print("Appointment Not Found!")
        cursor.close()
        return

    print("Current Details:", appointment)

    date_input = input(
        "Enter New Date (YYYY-MM-DD): "
    ).strip()

    time_input = input(
        "Enter New Time (HH:MM): "
    ).strip()

    reason = input("Enter New Reason: ").strip()

    print("\n1. Scheduled")
    print("2. Completed")
    print("3. Cancelled")

    status_choice = input("Select New Status: ").strip()

    if status_choice == "1":
        status = "Scheduled"
    elif status_choice == "2":
        status = "Completed"
    elif status_choice == "3":
        status = "Cancelled"
    elif status_choice == "":
        status = appointment["status"]
    else:
        print("Invalid Status!")
        cursor.close()
        return

    try:

        new_date = (
            datetime.strptime(date_input, "%Y-%m-%d").date()
            if date_input else appointment["appointment_date"]
        )

        new_time = (
            datetime.strptime(time_input, "%H:%M").time()
            if time_input else appointment["appointment_time"]
        )

    except ValueError:

        print("Invalid Date or Time Format!")
        cursor.close()
        return

    if status == "Scheduled" and new_date < date.today():
        print("A scheduled appointment cannot have a past date!")
        cursor.close()
        return

    reason = reason if reason else appointment["reason"]

    cursor.execute("""
        UPDATE appointments
        SET appointment_date=%s,
            appointment_time=%s,
            reason=%s,
            status=%s
        WHERE appointment_id=%s
    """, (
        new_date,
        new_time,
        reason,
        status,
        appointment_id
    ))

    conn.commit()

    print("Appointment Updated Successfully!")

    cursor.close()


# ----------------------------------------------------------
# 11. CANCEL APPOINTMENT
# ----------------------------------------------------------

def cancel_appointment():

    print("\n========== CANCEL APPOINTMENT ==========")

    try:
        appointment_id = int(
            input("Enter Appointment ID: ")
        )
    except ValueError:
        print("Invalid Appointment ID!")
        return

    cursor = conn.cursor()

    cursor.execute("""
        UPDATE appointments
        SET status = 'Cancelled'
        WHERE appointment_id = %s
        AND status = 'Scheduled'
    """, (appointment_id,))

    conn.commit()

    if cursor.rowcount > 0:

        print("Appointment Cancelled Successfully!")

    else:

        print("Scheduled Appointment Not Found!")

    cursor.close()


# ----------------------------------------------------------
# 12. APPOINTMENT REPORT
# ----------------------------------------------------------

def appointment_report():

    print("\n========== APPOINTMENT REPORT ==========")

    cursor = conn.cursor()

    cursor.execute("""
        SELECT status, COUNT(*)
        FROM appointments
        GROUP BY status
    """)

    records = cursor.fetchall()

    cursor.execute("""
        SELECT COUNT(*) FROM appointments
    """)

    total = cursor.fetchone()[0]

    print("Total Appointments:", total)

    for status, count in records:

        print(f"{status}: {count}")

    cursor.close()


# ----------------------------------------------------------
# 13. APPOINTMENT PIE CHART
# ----------------------------------------------------------

def appointment_pie_chart():

    print("\n========== APPOINTMENT PIE CHART ==========")

    cursor = conn.cursor()

    cursor.execute("""
        SELECT status, COUNT(*)
        FROM appointments
        GROUP BY status
    """)

    records = cursor.fetchall()

    cursor.close()

    if not records:

        print("No Appointment Data Available!")
        return

    labels = [row[0] for row in records]
    values = [row[1] for row in records]

    plt.figure(figsize=(9, 6))

    plt.pie(
        values,
        labels=labels,
        autopct="%1.1f%%",
        startangle=90,
        explode=[0.05] * len(values),
        shadow=True
    )

    plt.title(
        "Hospital Patient Appointment Status Report",
        fontsize=14,
        fontweight="bold"
    )

    plt.legend(labels, loc="best")

    plt.axis("equal")
    plt.tight_layout()

    plt.show()


# ----------------------------------------------------------
# 14. EXCEL EXPORT FUNCTION
# ----------------------------------------------------------

def export_excel(query, filename, sheet_name):

    try:

        df = pd.read_sql(query, conn)

        if df.empty:

            print("No Records Available For Excel Export!")
            return

        with pd.ExcelWriter(
            filename,
            engine="openpyxl"
        ) as writer:

            df.to_excel(
                writer,
                sheet_name=sheet_name,
                index=False
            )

            worksheet = writer.sheets[sheet_name]

            # Format heading
            for cell in worksheet[1]:

                cell.font = Font(
                    bold=True,
                    color="FFFFFF"
                )

                cell.fill = PatternFill(
                    fill_type="solid",
                    fgColor="2874A6"
                )

                cell.alignment = Alignment(
                    horizontal="center"
                )

            # Automatic column width
            for column in worksheet.columns:

                max_length = 0

                column_letter = get_column_letter(
                    column[0].column
                )

                for cell in column:

                    if cell.value is not None:

                        max_length = max(
                            max_length,
                            len(str(cell.value))
                        )

                worksheet.column_dimensions[
                    column_letter
                ].width = min(max_length + 4, 40)

            worksheet.freeze_panes = "A2"

            worksheet.auto_filter.ref = worksheet.dimensions

        print(
            f"Excel File Generated Successfully: {filename}"
        )

    except Exception as e:

        print("Excel Export Error:", e)


# ----------------------------------------------------------
# 15. EXPORT ALL PATIENTS
# ----------------------------------------------------------

def export_patients():

    query = """
        SELECT
            patient_id,
            name,
            age,
            contact,
            disease,
            doctor_name
        FROM patients
        ORDER BY patient_id
    """

    export_excel(
        query,
        "hospital_all_patients.xlsx",
        "Patients"
    )


# ----------------------------------------------------------
# 16. EXPORT ALL APPOINTMENTS
# ----------------------------------------------------------

def export_appointments():

    query = """
        SELECT
            a.appointment_id,
            p.patient_id,
            p.name AS patient_name,
            p.age,
            p.contact,
            p.disease,
            p.doctor_name,
            a.appointment_date,
            a.appointment_time,
            a.reason,
            a.status
        FROM appointments a
        INNER JOIN patients p
        ON a.patient_id = p.patient_id
        ORDER BY a.appointment_date DESC
    """

    export_excel(
        query,
        "hospital_all_appointments.xlsx",
        "Appointments"
    )


# ----------------------------------------------------------
# 17. EXPORT TODAY'S APPOINTMENTS
# ----------------------------------------------------------

def export_today_appointments():

    query = """
        SELECT
            a.appointment_id,
            p.name AS patient_name,
            p.contact,
            p.disease,
            p.doctor_name,
            a.appointment_date,
            a.appointment_time,
            a.reason,
            a.status
        FROM appointments a
        INNER JOIN patients p
        ON a.patient_id = p.patient_id
        WHERE a.appointment_date = CURDATE()
        ORDER BY a.appointment_time
    """

    export_excel(
        query,
        "hospital_today_appointments.xlsx",
        "Today's Appointments"
    )


# ----------------------------------------------------------
# 18. MAIN MENU
# ----------------------------------------------------------

def main_menu():

    if conn is None:

        print("MySQL Connection Failed!")
        return

    generate_sample_data()

    while True:

        print("\n")
        print("=" * 60)
        print("          HOSPITAL PATIENT MANAGEMENT SYSTEM")
        print("=" * 60)

        print("""
        1.  Add New Patient
        2.  Display All Patients
        3.  Search Patient
        4.  Update Patient
        5.  Delete Patient

        6.  Book Patient Appointment
        7.  Display All Appointments
        8.  Update Appointment
        9.  Cancel Appointment

        10. Appointment Report
        11. Appointment Status Pie Chart

        12. Export All Patients To Excel
        13. Export All Appointments To Excel
        14. Export Today's Appointments To Excel

        0.  Exit Application
        """)

        choice = input("Enter Your Choice: ").strip()

        if choice == "1":
            add_patient()

        elif choice == "2":
            display_patients()

        elif choice == "3":
            search_patient()

        elif choice == "4":
            update_patient()

        elif choice == "5":
            delete_patient()

        elif choice == "6":
            book_appointment()

        elif choice == "7":
            display_appointments()

        elif choice == "8":
            update_appointment()

        elif choice == "9":
            cancel_appointment()

        elif choice == "10":
            appointment_report()

        elif choice == "11":
            appointment_pie_chart()

        elif choice == "12":
            export_patients()

        elif choice == "13":
            export_appointments()

        elif choice == "14":
            export_today_appointments()

        elif choice == "0":

            print("\nThank You For Using Hospital Management System!")
            break

        else:

            print("Invalid Choice! Please Try Again.")


# ----------------------------------------------------------
# 19. APPLICATION ENTRY POINT
# ----------------------------------------------------------

if __name__ == "__main__":

    try:

        main_menu()

    except KeyboardInterrupt:

        print("\nApplication Interrupted!")

    except Error as e:

        print("MySQL Database Error:", e)

    finally:

        if conn is not None and conn.is_connected():

            conn.close()

            print("MySQL Connection Closed!")
