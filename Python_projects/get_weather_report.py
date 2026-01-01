import requests

def get_weather_report(city_name):
    # Your active API Key
    API_KEY = "29f287fdd48ecfa1068a74eb46063bca"
    url = f"https://api.openweathermap.org/data/2.5/weather?q={city_name}&appid={API_KEY}&units=metric"
    
    try:
        response = requests.get(url)
        data = response.json()
        
        if response.status_code == 200:
            temp = data["main"]["temp"]
            desc = data["weather"][0]["description"]
            # We use .title() to make sure the city name looks nice (e.g., delhi -> Delhi)
            return f"✅ Success! In {city_name.title()}, it is {temp}°C with {desc}."
        
        elif response.status_code == 404:
            return f"❌ Error: The city '{city_name}' was not found. Please check the spelling."
            
        else:
            return f"⚠️ API Error: {data.get('message')}"
            
    except Exception as e:
        return f"📡 Connection Error: {e}"

# --- USER INTERACTION ---
if __name__ == "__main__":
    print("=== Welcome to the Python Weather Finder ===")
    
    # This line asks the user for input
    user_city = input("Enter the name of the city: ")
    
    if user_city.strip() == "":
        print("You didn't enter a city name!")
    else:
        print(f"Fetching weather for {user_city}...")
        result = get_weather_report(user_city)
        print(result)

# import requests

# def get_weather_report():
#     # We define these INSIDE the function so there is no NameError
#     API_KEY = "29f287fdd48ecfa1068a74eb46063bca"
#     CITY = "Delhi"
#     url = f"https://api.openweathermap.org/data/2.5/weather?q={CITY}&appid={API_KEY}&units=metric"
    
#     try:
#         response = requests.get(url)
#         data = response.json()
        
#         if response.status_code == 200:
#             temp = data["main"]["temp"]
#             desc = data["weather"][0]["description"]
#             return f"Success! In {CITY}, it is {temp}°C with {desc}."
#         else:
#             # This tells us if the API key is still 'Invalid'
#             return f"API Error: {data.get('message')}"
            
#     except Exception as e:
#         return f"Connection Error: {e}"

# # This part actually triggers the code
# if __name__ == "__main__":
#     print("Connecting to weather service...")
#     result = get_weather_report()
#     print(result)
    
# ""

# # import requests

# # def get_weather_report(test_mode=False):
# #     # If we are testing, don't even call the API
# #     if test_mode:
# #         return {"temp": 42, "condition": "Haze", "msg": "TEST MODE: Delhi is hot!"}

# #     API_KEY = "29f287fdd48ecfa1068a74eb46063bca"
# #     CITY = "Delhi"
# #     url = f"https://api.openweathermap.org/data/2.5/weather?q={CITY}&appid={API_KEY}&units=metric"
    
# #     response = requests.get(url)
# #     if response.status_code == 200:
# #         data = response.json()
# #         return {
# #             "temp": data["main"]["temp"],
# #             "condition": data["weather"][0]["main"],
# #             "msg": f"Success! It is {data['main']['temp']}°C"
# #         }
# #     else:
# #         return None

# # # Run the test
# # if __name__ == "__main__":
# #     # Change test_mode to False once your API key starts working!
# #     report = get_weather_report(test_mode=True) 
# #     print(report["msg"])