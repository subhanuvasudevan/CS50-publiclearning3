from datetime import datetime
months=[
    "January",
    "February",
    "March",
    "April",
    "May",
    "June",
    "July",
    "August",
    "September",
    "October",
    "November",
    "December"
]
while True:
    try:
         date= input("date: ").strip()
         try:
             test = datetime.strptime(date, "%m/%d/%Y")
         except ValueError:
             test = datetime.strptime(date, "%B %d, %Y")

         converted = test.strftime("%Y/%m/%d").replace("/" ,"-")
         print(converted)
         break

    except ValueError:
            continue

