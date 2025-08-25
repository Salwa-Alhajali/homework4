hospital={
    "p1":{
        "name":"sara",
        "date":"12/12/2025",
         "time":"4:45PM"
    },
    "p2":{
        "name":"ahmed",
        "date":"22/2/2026",
         "time":"9:50PM"
    },
    "p3":{
        "name":"dina",
        "date":"12/12/2025",
         "time":"10:05AM"
    
}}

count=3
while True:
    choice=input("""
 1-add new appointment
 2-display all appointments
 3-delete appointment exist
 4-exit\n""")
    if choice=="1":
        count+=1
        name=input("enter the patient name\n")
        date=input("enter the date\n")
        time=input("enter the time\n")
       
        hospital["p"+str(count)]={"name":name,
                               "date":date,
                               "time":time}
    elif choice=="2":
        for i in hospital:
            print(f"{i}-name:{hospital[i]['name']},date:{hospital[i]['date']},time:{hospital[i]['time']} ")
    elif choice=="3":
        choice2=input("""
 p1
 p2
 p3...
 \n
        """)
        if choice2 in hospital:
            del hospital["p"+str(choice)]
            print(f"{choice2} deleted successfully.")
        else:
            print("not found")
            continue
    elif choice=="4":
        print("good bye...")
        break
