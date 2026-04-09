# Aarohi - Trauma Support App

A secure Flask app for trauma support with anonymous sharing, encrypted chat, and panic exit.

## Setup

```bash
cd trauma_support_app
pip install -r requirements.txt
python seed_psychologist.py   # Creates a psychologist (psych@aarohi.local / psych123)
python run.py
```

Open http://localhost:8080

## Features

### Secure Auth & Privacy
- **Anonymous mode** – Share without registration
- **Email/OTP** – Optional OTP login
- **Panic exit button** – Red "Exit" button always visible (bottom-right); redirects to safe external page
- **Encrypted chat** – Trauma content & messages encrypted at rest

### Trauma Sharing
- Anonymous trauma submission
- Optional anonymous toggle per submission
- Dashboard with submissions & active chats

### 1:1 Chat
- Real-time chat via Socket.IO
- Encrypted messages
- Voice message support (UI ready; backend placeholder)

### Anonymous Complaint System
- File complaint anonymously
- Categories: Harassment, Assault, Domestic Violence
- Optional evidence attachment (images, PDF, doc)
- Ready for future NGO forwarding (NCW, Childline India, etc.)

### Booking
- Schedule sessions with psychologists

## Color Palette (CSS)
- Primary: #6E2EB3
- Secondary: #4A1F8D
- Lavender: #CFC1EA
- White: #FFFFFF
- Cream: #E8E0CE
