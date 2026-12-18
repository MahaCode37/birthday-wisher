from datetime import datetime
import pandas as pd
import random
import smtplib
import os
from dotenv import load_dotenv

load_dotenv()
MY_EMAIL = os.getenv("MY_EMAIL")
MY_PASSWORD = os.getenv("MY_PASSWORD")

if not MY_EMAIL or not MY_PASSWORD:
    raise SystemExit("Set MY_EMAIL and MY_PASSWORD in your .env file")

today = datetime.now()
today_tuple = (today.month,today.day)

data = pd.read_csv('birthdays.csv')
assert isinstance(data, pd.DataFrame)

birthday_dict = {(row["month"], row["day"]): row for row in data.to_dict(orient="records")}

if today_tuple in birthday_dict:
    birthday_person = birthday_dict[today_tuple]
    file_path = f'letter_templates/letter_{random.randint(1,3)}.txt'

    with open(file_path) as letter_file:
        contents = letter_file.read()
        contents = contents.replace('[NAME]',birthday_person['name'])

    with smtplib.SMTP('smtp.gmail.com',587) as connection:
        connection.starttls()
        connection.login(MY_EMAIL,MY_PASSWORD)
        connection.sendmail(from_addr=MY_EMAIL,
                            to_addrs=birthday_person['email'],
                            msg=f'Subject: HAPPY BIRTHDAY!\n\n{contents}' )
