# Birthday Wisher 🎂

A Python script that automatically sends a birthday email to anyone whose birthday is today. It picks a random letter template, puts the person's name in it, and sends it through Gmail.

## How it works

1. Reads `birthdays.csv` (name, email, year, month, day) with pandas.
2. Checks whether today's month and day match any row.
3. Picks one of three letter templates from `letter_templates/` at random.
4. Replaces `[NAME]` in the letter with the person's name.
5. Logs in to Gmail with `smtplib` and sends the email.

## Tech used

- Python
- pandas
- smtplib (Gmail SMTP)
- python-dotenv (to keep the email and password out of the code)

## Project structure

```
birthday-wisher/
├── main.py                  # main script
├── letter_templates/        # letter_1.txt, letter_2.txt, letter_3.txt
├── birthdays.example.csv    # sample data (copy to birthdays.csv)
├── .env.example             # sample settings (copy to .env)
├── requirements.txt
└── .gitignore
```

## Setup

1. Clone the repository and go into the folder:
   ```bash
   git clone https://github.com/MahaCode37/birthday-wisher.git
   cd birthday-wisher
   ```
2. Install the packages:
   ```bash
   pip install -r requirements.txt
   ```
3. Create your Gmail App Password. Turn on 2-Step Verification in your Google Account, then go to Security → App passwords.
4. Copy `.env.example` to `.env` and fill in your details:
   ```
   MY_EMAIL=your_email@gmail.com
   MY_PASSWORD=your_app_password
   ```
5. Copy `birthdays.example.csv` to `birthdays.csv` and add your own entries. Keep the same columns: `name,email,year,month,day`.
6. Write your wishes in the files in `letter_templates/`. Use `[NAME]` where the person's name should go.

## Run

```bash
python main.py
```

If today matches a birthday in `birthdays.csv`, an email is sent. Otherwise the script finishes without doing anything.

## Security

- `.env` and `birthdays.csv` are listed in `.gitignore`, so your password and your contacts' emails are never uploaded.
- Use a Gmail **App Password**, not your normal password.

## What I learned

- Reading CSV data with pandas and looking up records with a dictionary
- Sending emails with `smtplib` and Gmail SMTP
- Keeping secrets out of code with environment variables
- Using Git and GitHub, including `.gitignore`

## Author

Mahadevi P – [GitHub](https://github.com/MahaCode37) | [LinkedIn](https://linkedin.com/in/mahadevip)
