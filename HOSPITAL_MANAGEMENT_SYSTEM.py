import mysql.connector

#connect to mysql
conn= mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="hospital"
)

cursor = conn.cursor()

def adddoctor(Doctor_name,doctor_field,contact_no,Address):
    query = "INSERT INTO doctor (Doctor_name,doctor_field,contact_no,Address) VALUES (%s, %s, %s, %s)"
    cursor.execute(query, (Doctor_name,doctor_field,contact_no,Address))
    conn.commit()
    print(" doc_acct create successful")


def read_doctors():
    cursor.execute("SELECT * FROM Doctor")
    for (id, Doctor_name,doctor_field,contact_no,Address) in cursor.fetchall():
        print(f"ID: {id}, Doctor_name: {Doctor_name}, doctor_field: {doctor_field}, contact_no: {contact_no},Address:{Address}")

def update_doctor(doctor_id,Doctor_name,doctor_field,contact_no,Address):
    query = "UPDATE doctor SET Doctor_name=%s, doctor_field=%s, contact_no=%s,Address=%s  WHERE id=%s"
    cursor.execute(query, (doctor_id,Doctor_name,doctor_field,contact_no,Address))
    conn.commit()
    print("doctor updated successfully.")

def delete_doctor(doctor_id):
    query = "DELETE FROM doctor WHERE id=%s"
    cursor.execute(query, (doctor_id,))
    conn.commit()
    print("doctor deleted successfully.")

def patients(patient_name,diseases_name,contact_no,Address):
    query = "INSERT INTO patients  (patient_name,diseases_name,contact_no,Address) VALUES (%s, %s, %s,%s)"
    cursor.execute(query, (patient_name,diseases_name,contact_no,Address))
    conn.commit()
    print("pat_reg create successful")

def read_patients():
    cursor.execute("SELECT * FROM patients")
    for (Registration_id, patient_name,diseases_name,contact_no,Address) in cursor.fetchall():
        print(f"ID: {Registration_id}, patient_name: {patient_name}, diseases_name: {diseases_name}, contact_no: {contact_no},Address:{Address}")

def update_patients(Registration_id,patient_name,diseases_name,contact_no,Address):
    query = "UPDATE patients SET patient_name=%s, diseases_name=%s, contact_no=%s,Address=%s  WHERE Registration_id=%s"
    cursor.execute(query, (Registration_id,patient_name,diseases_name,contact_no,Address))
    conn.commit()
    print("patients updated successfully.")


def delete_patients(Registration_id):
    query = "DELETE FROM patients WHERE Registration_id=%s"
    cursor.execute(query, (Registration_id,))
    conn.commit()
    print("doctor deleted successfully.")

def booking(patient_id,doctor_id,diseases_name,booking_date,booking_time,booking_status,doctor_name,patient_name):
    query = "INSERT INTO booking (patient_id,doctor_id,diseases_name,booking_date,booking_time,booking_status,doctor_name,patient_name) VALUES (%s, %s, %s, %s,%s, %s, %s, %s)"
    cursor.execute(query, (patient_id,doctor_id,diseases_name,booking_date,booking_time,booking_status,doctor_name,patient_name))
    conn.commit()
    print("BOOKING successful")

def check_booking():
    cursor.execute("SELECT * FROM booking")
    for (booking_id,patient_id,doctor_id,diseases_name,booking_date,booking_time,booking_status,doctor_name,patient_name) in cursor.fetchall():
        print(f"ID: {booking_id}, patient_id: {patient_id}, doctor_id: {doctor_id}, diseases_name: {diseases_name}, booking_date:{booking_date}, booking_time: {booking_time}, booking_status:{booking_status},doctor_name: {doctor_name}, patient_name: {patient_name} ")

def update_booking(patient_id,doctor_id,diseases_name,booking_date,booking_time,booking_status,doctor_name,patient_name):
    query = "UPDATE booking SET patient_id=%s, doctor_id=%s, diseases_name=%s, booking_date=%s, booking_time=%s, booking_status=%s, doctor_name=%s, patient_name=%s   WHERE booking_id=%s"
    cursor.execute(query, (patient_id,doctor_id,diseases_name,booking_date,booking_time,booking_status,doctor_name,patient_name))
    conn.commit()
    print("update booking successfully.")

def delete_booking(patient_id):
    query = "DELETE FROM doctor WHERE booking_id=%s"
    cursor.execute(query, (patient_id,))
    conn.commit()
    print("booking deleted successfully.")



def main():
    while True:
        print("\n--- CRUD Menu ---")
        print("1. adddoctor")
        print("2. read_doctors")
        print("3. update_doctor")
        print("4. delete_doctor")
        print("5. Registration_id")
        print("6. read_patients")
        print("7. update_patients")
        print("8. delete_patients")
        print("9. booking")
        print("10.check_booking")
        print("11. update_booking")
        print("11. delete_booking")
        print("12. exit")

        choice = input("Enter choice: ")
        
        if choice == '1':
            Doctor_name = input("enter  doctor name: ")
            doctor_field = input("enter doctor field: ")
            contact_no = input("enter contact no:")
            Address = input("enter Address:")
            adddoctor(Doctor_name,doctor_field,contact_no,Address)
        elif choice == '2':
            read_doctors()
        elif choice == '3':
            doctor_id = int(input("Enter user ID to update: "))
            Doctor_name = input("Enter new name: ")
            doctor_field = input("Enter new email: ")
            contact_no = int(input("Enter new age: "))
            Address = input("enter new Address:")
            update_doctor(doctor_id, Doctor_name, doctor_field, contact_no,Address)
        elif choice == '4':
            doctor_id = int(input("Enter user ID to delete: "))
            delete_doctor(doctor_id)
        elif choice == '5':
            patient_name = input("enter  patient name: ")
            diseases_name = input("enter diseases name: ")
            contact_no = input("enter contact no:")
            Address = input("enter Address:")
            patients(patient_name,diseases_name,contact_no,Address)
        elif choice == '6':
            read_patients()
        elif choice == '7':
            Registration_id = int(input("Enter Registration_id to update: "))
            patient_name = input("Enter new patient name: ")
            diseases_name = input("Enter new diseases name: ")
            contact_no = int(input("Enter new contact no: "))
            Address = input("enter new Address:")
            update_patients(Registration_id, patient_name, diseases_name, contact_no,Address)
        elif choice == '8':
            Registration_id = int(input("Enter Registration_id to delete: "))
            delete_patients(Registration_id)
        elif choice == '9':
            patient_id = int(input("enter patient_id: "))
            doctor_id = int(input("enter doctor_id: "))
            diseases_name = input("enter diseases_name: ")
            booking_date = int(input("enter booking date"))
            booking_time = int(input("enter booking time"))
            booking_status = input("enter booking_status: ")
            doctor_name = input("enter doctor_name: ")
            patient_name = input("enter patient_name: ")
            booking(patient_id,doctor_id,diseases_name,booking_date,booking_time,booking_status,doctor_name,patient_name)
        elif choice == '10':
            check_booking()
        elif choice == '11':
            patient_id = int(input("enter patient_id: "))
            doctor_id = int(input("enter doctor_id: "))
            diseases_name = input("enter diseases_name: ")
            booking_date = int(input("enter booking date"))
            booking_time = int(input("enter booking time"))
            booking_status = input("enter booking_status: ")
            doctor_name = input("enter doctor_name: ")
            patient_name = input("enter patient_name: ")
            update_booking(booking_id,patient_id,doctor_id,diseases_name,booking_date,booking_time,booking_status,doctor_name,patient_name)
        elif choice == '11':
            Booking_id = int(input("Enter Booking_id to delete: "))
            delete_booking(booking_id)
        elif choice == '12':
            break
            
        
            
        else:
            print("Invalid choice. Try again.")

    cursor.close()
    conn.close()

if __name__ == "__main__":
    main()

