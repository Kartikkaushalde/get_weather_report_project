import requests
import smtplib
from email.message import EmailMessage

# --- CONFIGURATION ---
API_KEY = "29f287fdd48ecfa1068a74eb46063bca"
CITY = "Delhi"
# For the email part:
SENDER_EMAIL = "your_email@gmail.com" 
SENDER_PASSWORD = "your_app_password" # See step below to get this
RECEIVER_EMAIL = "your_email@gmail.com" # You can send it to yourself!

def get_weather_report():
    """Fetches real-time weather for Delhi."""
    url = f"https://api.openweathermap.org/data/2.5/weather?q={CITY}&appid={API_KEY}&units=metric"
    
    try:
        response = requests.get(url)
        data = response.json()
        
        if response.status_code == 200:
            temp = data["main"]["temp"]
            condition = data["weather"][0]["main"]
            description = data["weather"][0]["description"]
            
            return {
                "temp": temp,
                "condition": condition,
                "msg": f"Currently {temp}°C in Delhi with {description}."
            }
        else:
            print("Failed to get data from API.")
            return None
    except Exception as e:
        print(f"Error: {e}")
        return None

def send_alert(message_content):
    """Sends an automated email alert."""
    msg = EmailMessage()
    msg.set_content(message_content)
    msg["Subject"] = f"Delhi Weather Alert: Action Required!"
    msg["From"] = SENDER_EMAIL
    msg["To"] = RECEIVER_EMAIL

    try:
        # Connect to Gmail's server
        with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
            server.login(SENDER_EMAIL, SENDER_PASSWORD)
            server.send_message(msg)
            print("✅ Alert email sent successfully!")
    except Exception as e:
        print(f"❌ Failed to send email: {e}")

# --- MAIN LOGIC ---
weather = get_weather_report()

if weather:
    print(weather["msg"])
    
    # TRIGGER: Define when you want to be alerted
    # Example: Alert if it's raining or if temperature is above 35°C (Delhi heat!)
    if "Rain" in weather["condition"] or weather["temp"] > 35:
        print("Conditions met. Sending alert...")
        send_alert(f"Weather Warning for Delhi: {weather['msg']}")
    else:
        print("Weather is normal. No alert sent.")