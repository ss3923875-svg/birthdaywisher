##################### Hard Starting Project ######################
import random
import smtplib

import pandas
import csv
import datetime as dt
# 1. Update the birthdays.csv with your friends & family's details. 
# HINT: Make sure one of the entries matches today's date for testing purposes. 



# 2. Check if today matches a birthday in the birthdays.csv
# HINT 1: Only the month and day matter. 
# HINT 2: You could create a dictionary from birthdays.csv that looks like this:
# birthdays_dict = {
#     (month, day): data_row
# }
letter = ["letter_1.txt","letter_2.txt","letter_3.txt"]
random_letter = random.choice(letter)


birthdays_dict = {}

with open("birthdays.csv") as data_file:
    reader = csv.DictReader(data_file)
    for row in reader:
        key = (int(row["month"]), int(row["day"]))
        birthdays_dict[key] = row

today = dt.datetime.now()
today_tuple = (today.month, today.day)


#HINT 3: Then you could compare and see if today's month/day matches one of the keys in birthday_dict like this:
# if (today_month, today_day) in birthdays_dict:
# if today == bd_day and today_mon == bd_month:

if today_tuple in birthdays_dict:
    birthday_person = birthdays_dict[today_tuple]

    with open(f"letter_templates/{random_letter}", mode="r") as data:
        letter_content = data.read()
        letter_content = letter_content.replace("[NAME]", birthday_person["name"])

    # Split into lines, ignore completely empty lines, and join them back with a single newline
    cleaned_lines = [line for line in letter_content.splitlines() if line.strip()]
    tight_letter = "\n".join(cleaned_lines)

    print(tight_letter)



# 3. If step 2 is true, pick a random letter from letter templates and replace the [NAME] with the person's actual name from birthdays.csv
# HINT: https://www.w3schools.com/python/ref_string_replace.asp




# 4. Send the letter generated in step 3 to that person's email address.
# HINT: Gmail(smtp.gmail.com), Yahoo(smtp.mail.yahoo.com), Hotmail(smtp.live.com), Outlook(smtp-mail.outlook.com)
    my_email = "ss4485495@gmail.com"
    password = "silf bjcm sklz mfhl"

    with smtplib.SMTP("smtp.gmail.com") as connection:
        connection.starttls()
        connection.login(user= my_email,password=password)
        connection.sendmail(from_addr=my_email,to_addrs="ssaim10@yahoo.com",msg=f"Subject:H B D \n\n{tight_letter}")



