import mysql.connector
import bcrypt

# connect with mysql database
conn=mysql.connector.connect(
    host='localhost',
    user='root',
    password='root',
    database='hospital'
)
cursor=conn.cursor()

# create a salt to encrypt
salt=bcrypt.gensalt()


# admin function and details
class admin:

    def __init__(self):
        self.username=None

    def login(self):
        auth=Authentication()
        print('1.Login')
        print('2.Exit')
        opt=input('Enter the Option Login : ')
        if opt=='1':
            log=auth.login()
            if log:
                self.username=log
                self.main()
        elif opt=='2':
            self.username=None
            print("Admin Logout")
            return
        else:
            print('Invalid Option')
        self.login()

    def main(self):
        if not self.username:
            return
        print('1.Add Doctor')
        print('2.Delete Doctor')
        print('3.Doctor details')
        print('4.Pateint Details')
        print('5.Change PassWord')
        print('6.Exit')
        opt=input("Enter the option : ")
        if opt=='1':
            self.add_doctor()
        elif opt=='2':
            self.delete_doctor()
        elif opt=='3':
            self.doctor_details()
        elif opt=='4':
            self.patient_details()
        elif opt=='5':
            Authentication().change_password(self.username)
        elif opt=='5':
            return
        else:
            print('Invalid Option')
        self.main()

    def add_doctor(self):
        doctor_name=input("Enter Doctor Name : ")
        department=input("Enter a Department : ")
        specialization=input("Enter a Specialization : ")
        phone_number=input("Enter a Phone Number : ")
        cursor.execute("select * from doctor where Phone_Number=%s",(phone_number,))
        user=cursor.fetchone()

        # check doctor already in our hospital with phone number
        if user:
            print('This doctor already in Our Hospital')
            return

        # add doctor in doctor table
        cursor.execute('insert into doctor(name,department,specialization,phone_number) values(%s,%s,%s,%s)',(doctor_name,department,specialization,phone_number))
        conn.commit()

        # register a doctor in authentication and gives username and password
        auth=Authentication()
        auth.register('doctor')

    def delete_doctor(self):
        cursor.execute('select * from doctor')
        result=cursor.fetchall()
        for i in result:
            print(f'Doctor id = {i[0]} , Doctor Name = {i[1]} , Doctor Department = {i[2]} , Doctor Specialization = {i[3]} , Number = {i[4]} , Availability = {i[5]}')
        doc_id=input('Enter Id to Delete a Doctor : ')

        #check doctor id is number or not
        if doc_id.isdigit():
            cursor.execute('select doctor_id from doctor where doctor_id not in(select doctor_id from doctor_queue) limit 1')
            n_id=cursor.fetchone()

            # doctor not have appoinment or not
            if n_id:
                cursor.execute('update appoinment set doctor_id=%s where doctor_id=%s',(n_id[0],int(doc_id)))
                conn.commit()
            cursor.execute('select name,username from doctor where doctor_id=%s',(int(doc_id),))
            name=cursor.fetchone()

            # delete doctor from authentication and doctor table
            if name:
                cursor.execute("delete from authentication where username=%s",(name[1],))
                conn.commit()
            print(f"{name[0]} is removed")
            
    def doctor_details(self):
        cursor.execute('select * from doctor')
        result=cursor.fetchall()
        for i in result:
            print(f'Doctor id = {i[0]} , Doctor Name = {i[1]} , Doctor Department = {i[2]} , Doctor Specialization = {i[3]} , Number = {i[4]} , Availability = {i[5]}')
        doc_id=input('Enter Id to show there Treatment Details : ')

        #check doctor id is number or not
        if doc_id.isdigit():
            cursor.execute('select * from treatment where doctor_id=%s',(int(doc_id),))
            res=cursor.fetchone()

            # check doctor id is valid or not
            if res:
                print(f'Appoinment id = {res[1]} , Doctor Id = {res[2]} , Tablet = {res[3]} , Injection = {res[4]} , Description = {res[5]}')
            else:
                print("That doctor not treated a patient")

    def patient_details(self):
        cursor.execute('select * from patient')
        patients=cursor.fetchall()
        for i in patients:
            print(f'Pateint id = {i[0]} , Patient Name = {i[1]} , Age = {i[2]} , gender = {i[3]} , Phone_Number = {i[4]} , Address = {i[5]}')
        patient_id=input('See Patient Appoinment Enter Patient id : ')

        #check doctor id is number or not
        if patient_id.isdigit():
            cursor.execute('select * from appoinment where patient_id=%s',(int(patient_id),))
            app=cursor.fetchone()

            # check appoinment id valid or not
            if app:
                print(f'Appoinment id = {app[0]} , Appoinment date = {app[1]} , Status = {app[2]} , Disease = {app[3]} , Patient id = {app[4]} , Doctor id = {app[5]}')
            else:
                print('Wrong appoinment id ')
        else:
            print('Invalid Id')

    
# doctor function and details 
class doctor:

    def __init__(self):
        self.username=None
    
    def login(self):
        auth=Authentication()
        print('1.Login')
        print('2.Exit')
        opt=input('Enter the Option Login : ')
        if opt=='1':
            log=auth.login()
            if log:
                self.username=log
                self.main()
        elif opt=='2':
            self.username=None
            print(f"{self.username} is logout")
            return
        else:
            print('Invalid Option')
        self.login()
    
    def main(self):
        if not self.username:
            return
        print('1.Show Appoinment')
        print('2.Show patient details')
        print('3.Change Password')
        print('4.Exit')
        opt=input('Enter a Option : ')

        if opt=='1':
            self.appoinment()
        elif opt=='2':
            self.patient_details()
        elif opt=='3':
            Authentication().change_password(self.username)
            self.username=None
        elif opt=='4':
            return
        else:
            print("Invalid Option")
        self.main()

    def appoinment(self):
        cursor.execute('select doctor_id from doctor where username=%s',(self.username,))
        doc_id=cursor.fetchone()[0]

        cursor.execute('select * from appoinment where doctor_id=%s',(doc_id,))
        result=cursor.fetchall()

        for row in result:
            print(f'Appoinment id = {row[0]} , Appoinment Date = {row[1]} , Status = {row[2]} , Disease = {row[3]} , Patient id = {row[4]} ')

        treat=input('Enter a Appoinment id to show a Treament Details :')
        self.treatment_details(treat,doc_id)
        

        patient_id=input('Enter Patient id : ')
        self.patient_details(patient_id)
        
    def treatment_details(self,treat,doc_id):
        #Check treatment id is valid or not
        if treat.isdigit():
            cursor.execute('select * from treatment where doctor_id=%s and appoinment_id=%s',(doc_id,int(treat)))
            treatment=cursor.fetchone()
            if treatment:
                print(f'Appoinment id = {treatment[1]} , Doctor id = {treatment[2]} , Tablet = {treatment[3]} , Injection = {treatment[4]} , Description = {treatment[5]}')
            else:
                print('No Treatment for that patient')
        else:
            print("Invalid Appoinment Id")
    
    def treatment(self):

        cursor.execute('select appoinment_id,doctor_id,Disease from appoinment where doctor_id in (select doctor_id from doctor where username=%s) and status=%s',(self.username,'Pending'))
        result=cursor.fetchone()

        if result:
            print(result[2])
            tablet=input('Suggest for Tablet : ')
            injection=input("Suggest for injection : ")
            description = input("Details of patient and Treatment : ")

            cursor.execute('insert into treatment(appoinment_id,doctor_id,tablet,injection,description,username) values(%s,%s,%s,%s,%s,%s)',(result[0],result[1],tablet,injection,description,self.username))
            conn.commit()
            print("Treatment Successfully")
        else:
            print('No appoinment is pending')
            
    def patient_details(self,patient_id):
        if patient_id.isdigit():
            cursor.execute('select * from patient where patient_id=%s',(int(patient_id),))
            pat=cursor.fetchone()

            if pat:
                print(f'Patient Name = {pat[1]} , Patient Age = {pat[2]} , Gender = {pat[3]} , Phone Number = {pat[4]} , Address = {pat[5]}')
            else:
                print('Patient id is not in your patient list')
        else:
            print('Invalid Patient id')
    

#pateint function and details
class patient:

    def __init__(self):
        self.username=None

    def Login(self):
        auth=Authentication()
    
        print('1.Login')
        print('2.Register')
        print('3.Exit')
        patient_option=(input("Enter a Option(1/2/3) : "))
        if patient_option=='1':
            log=auth.login()
            if log:
                self.username=log
                self.Main()
        elif patient_option=='2':
            auth.register("patient")
        elif patient_option=='3':
            return
        else:
            print("Invalid Option")
        self.Login()
    
    def Main(self):
        if not self.username:
            return
        print('1.Book Appoinment')
        print('2.Cancel Appoinment')
        print('3.View Appoinment')
        print('4.Change Password')
        print('5.Logout')
        patient_opt=input("Enter a Option : ")
        if patient_opt=='1':
            self.book_appoinment()
        elif patient_opt=='2':
            self.cancel_appoinment()
        elif patient_opt=='3':
            self.view_appoinment()
        elif patient_opt=='4':
            Authentication().change_password(self.username)
            self.username=None
        elif patient_opt=='5':
            self.username=None
            return
        else:
            print("Invalid Option, Try again")
            
        self.Main()
        
    def book_appoinment(self):
        patient_name=input("Enter Patient Name : ")
        patient_age=int(input("Enter a Patient Age : "))
        patient_gender=input("Enter a gender : ")
        phone_number=input("Enter a Phone Number : ")
        address=input("Enter a Address : ")
        disease=input("Enter a Disease : ")
        date=input("Enter a Date (yyyy/mm/dd) : ")

        # Add appoinment in table
        cursor.execute("insert into patient(name,age,gender,phone_number,address) values(%s,%s,%s,%s,%s)",
                       (patient_name,patient_age,patient_gender,phone_number,address))
        conn.commit()

        cursor.execute('select doctor_id from doctor ' \
        'where doctor_id not in(select doctor_id from doctor_queue) limit 1 ')
        doc_id=cursor.fetchone()

        #checking doctor is available or not
        if doc_id:
            cursor.execute('select patient_id from patient where phone_number=%s and name=%s limit 1',(phone_number,patient_name))
            patient_id=cursor.fetchone()[0]
            
            cursor.execute(
    "INSERT INTO appoinment(appoinment_date, disease, patient_id, doctor_id,username) VALUES (%s, %s, %s, %s,%s)",
    (date, disease, patient_id, doc_id[0],self.username)
    )
            conn.commit()

            cursor.execute('update doctor set is_available=%s where doctor_id=%s',(False,doc_id[0]))
            conn.commit()
            
            cursor.execute("insert into doctor_queue(doctor_id) values(%s)",(doc_id[0],))
            conn.commit()

            print(f'{patient_name} appoinment Booked')
        else:
            print('doctor not available , Please be Wait')
    
    def cancel_appoinment(self):
        cursor.execute("""
            SELECT 
                app.Appoinment_id,
                app.appoinment_date,
                app.disease,
                pat.name,
                pat.age,
                pat.gender,
                doc.name,
                doc.specialization,
                doc.doctor_id,
                pat.patient_id
            FROM Appoinment AS app
            JOIN patient AS pat ON pat.patient_id = app.patient_id
            JOIN doctor AS doc ON doc.doctor_id = app.doctor_id
            WHERE app.status = %s and app.username=%s;
        """,('pending',self.username))
        
        result = cursor.fetchall()
        
        if not result:
            print("No pending appointments found.")
            return

        for row in result:
            print(f'Appoinment id={row[0]} , Appointment Date= {row[1]}, disease = {row[2]} , '
                f'patient name = {row[3]}, patient age = {row[4]} , patient gender = {row[5]} , '
                f'doctor name = {row[6]} , doctor Specialization = {row[7]}')
        
        
        app_id = int(input("Enter appointment id to cancel: "))
        
       
        row_to_cancel = None
        for row in result:
            if row[0] == app_id:
                row_to_cancel = row
                break
        
        if not row_to_cancel:
            print("Invalid Appointment ID!")
            return

        cursor.execute(
            "UPDATE Appoinment SET status=%s WHERE Appoinment_id=%s",
            ('Cancelled', app_id)
        )
        conn.commit()
        
        doctor_id = row_to_cancel[8]
        cursor.execute(
            "UPDATE doctor SET is_available=%s WHERE doctor_id=%s",
            (True, doctor_id)
        )
        conn.commit()
        
        cursor.execute(
            "DELETE FROM doctor_queue WHERE doctor_id=%s",
            (doctor_id,)
        )
        conn.commit()
        
        
        print("Appointment Cancelled Successfully!")

    def view_appoinment(self):
        cursor.execute("""
            SELECT 
                app.Appoinment_id,
                app.Appoinment_date,
                app.Status,
                app.Disease,
                pat.Patient_id,
                pat.Name AS 'Patient Name',
                pat.Age,
                pat.Gender,
                doc.Doctor_id,
                doc.Name AS 'Doctor Name',
                doc.Specialization
            FROM Appoinment AS app
            JOIN Patient AS pat ON pat.Patient_id = app.Patient_id
            JOIN Doctor AS doc ON doc.Doctor_id = app.Doctor_id
            WHERE app.username = %s;
        """, (self.username,))  # ✅ pass the logged-in user from __init__

        result = cursor.fetchall()

        if not result:
            print("No appointments found for you.")
            return

        for row in result:
            print(f"Appointment ID: {row[0]}, Date: {row[1]}, Status: {row[2]}, Disease: {row[3]}")
            print(f"Patient: {row[5]} ({row[6]} yrs, {row[7]})")
            print(f"Doctor: {row[9]} ({row[10]})\n")
        
        details =input('if You Want to See Details of Treatment Enter Appoinment Id or Enter the button : ')
        if details and details.isalnum():
            cursor.execute('select appoinment_id from appoinment where appoinment_id=%s and status=%s',(int(details),'completed'))
            appoinment_id=cursor.fetchone()
            if appoinment_id:
                self.details_treatment(appoinment_id[0])
    
    def details_treatment(self,appoinment_id):
        cursor.execute('select * from treatment where appoinment_id=%s',(appoinment_id,))
        result=cursor.fetchone()
        print(f'\nAppoinment Id = {result[1]} \n'
              f'Tablet = {result[3]} \n'
              f'Injection = {result[4]} \n'
              f'Description = {result[5]} \n')

class Authentication:

    def login(self):
        Username=input("Enter your username: ")
        Password=input("Enter your password: ")
        cursor.execute('select password from authentication where username=%s',(Username,))
        result = cursor.fetchone()
        if result:
            hashed=result[0]
            if bcrypt.checkpw(Password.encode(),hashed.encode()):
                print("Logged")
                return Username
            else:
                print("Wrong Password")
                return False
        else:
            print("UserName Not Found")
            return False
        
    def register(self,role):
    
        Username=input("Enter a username: ")
        Password=input("Enter a password: ")
        cursor.execute('select count(*) from Authentication where username=%s',(Username,))
        result=cursor.fetchone()[0]
        if result==0:
            self.__strore(Username,Password,role)
        else:
            print("UserName Already Exist , Try Another")
            self.register(role)

    def __strore(self,Username,Password,role):
        Hashed_Password=bcrypt.hashpw(Password.encode(), salt)
        cursor.execute('insert into authentication(username,password,role) values(%s,%s,%s)',(Username,Hashed_Password,role))
        conn.commit()
        print(f'{Username} is Succesfully Registed')
        return
    
    def change_password(self,username):
        old_password=input("Enter Old Password : ")
        new_password = input('Enter New Password : ')

        cursor.execute('select password from authentication where username=%s',(username,))
        result=cursor.fetchone()[0]

        store_hash=result.encode()

        if bcrypt.checkpw(old_password.encode(),store_hash):
            new_password_hash=bcrypt.hashpw(new_password.encode(),salt)

            cursor.execute('update authentication set password=%s where username=%s',(new_password_hash,username))
            conn.commit()
            print("Updated Password")
        else:
            print("Incorrect Old Password")

def Main():

    print("1.Patient")
    print('2.Doctor')
    print('3.Admin')
    print("4.Exit")
    main_option=(input("Enter a Option (1/2/3/4) : "))
    if main_option=='1':
        patients=patient()
        patients.Login()
    elif main_option=='2':
        doctors=doctor()
        doctors.login()
    elif main_option=='3':
        admins=admin()
        admins.login()
    elif main_option=='4':
        return
    else:
        print("Invalid Option")
    Main()
Main()
