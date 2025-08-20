from tkinter import *
import tkinter as tk
from geopy import Nominatim
from tkinter import messagebox
from timezonefinder import TimezoneFinder
from datetime import datetime
import requests
import pytz

root = Tk()
root.title("Ekansh's Weather App")
root.geometry("900x600+300+200")
root.resizable(False, False)

API_KEY = "f7ba32902f049daa86835ff********"  # Replace with your own API key from OpenWeatherMap


def getWeather():
    try:
        city = textfield.get()
        if not city:
            raise ValueError("City name cannot be empty")

        # Geocoding city to get lat/lon
        geolocator = Nominatim(user_agent="geoapiExercises")
        location = geolocator.geocode(city)
        if location is None:
            raise ValueError(f"City '{city}' not found")

        obj = TimezoneFinder()
        result = obj.timezone_at(lng=location.longitude, lat=location.latitude)

        home = pytz.timezone(result)
        local_time = datetime.now(home)
        current_time = local_time.strftime("%I:%M %p")
        clock.config(text=current_time)
        name.config(text="3-DAY WEATHER FORECAST")

        # Fetch weather forecast for 3 days
        lat, lon = location.latitude, location.longitude
        api_url = f"https://api.openweathermap.org/data/2.5/onecall?lat={lat}&lon={lon}&exclude=hourly,minutely&units=metric&appid={API_KEY}"
        json_data = requests.get(api_url).json()

        if "daily" not in json_data:
            raise ValueError("Invalid weather data received")

        # Fetch daily data for the next 3 days
        for i in range(3):
            day_data = json_data['daily'][i]
            temp_day = int(day_data['temp']['day'])
            condition_day = day_data['weather'][0]['main']
            description_day = day_data['weather'][0]['description']

            if i == 0:
                day1_temp.config(text=f"{temp_day}°C")
                day1_cond.config(text=f"{condition_day} | {description_day}")
            elif i == 1:
                day2_temp.config(text=f"{temp_day}°C")
                day2_cond.config(text=f"{condition_day} | {description_day}")
            elif i == 2:
                day3_temp.config(text=f"{temp_day}°C")
                day3_cond.config(text=f"{condition_day} | {description_day}")

    except Exception as e:
        messagebox.showerror("Weather App", f"Error: {e}")


# Search Box
Search_image = tk.PhotoImage(file="Copy of search.png")
myimage = Label(image=Search_image)
myimage.place(x=20, y=20)

textfield = tk.Entry(root, justify="center", width=17, font=("poppins", 25, "bold"), bg="#404040", border=0, fg="white")
textfield.place(x=50, y=40)
textfield.focus()

Search_icon = tk.PhotoImage(file="Copy of search_icon.png")
myimage_icon = Button(image=Search_icon, borderwidth=0, cursor="hand2", bg="#404040", command=getWeather)
myimage_icon.place(x=400, y=34)

# logo
Logo_image = tk.PhotoImage(file="Copy of logo.png")
Logo = Label(image=Logo_image)
Logo.place(x=150, y=100)

# bottom box
Frame_image = tk.PhotoImage("Copy of box.png")
Frame_myimage = Label(image=Frame_image)
Frame_myimage.pack(padx=5, pady=5, side=BOTTOM)

# time
name = Label(root, font=("arial", 15, "bold"))
name.place(x=30, y=100)
clock = Label(root, font=("Helvetica", 20))
clock.place(x=30, y=130)

# Labels for days
day1_label = Label(root, text="Day 1", font=("Helvetica", 15, "bold"), fg="white", bg="#1ab5ef")
day1_label.place(x=120, y=250)
day1_temp = Label(root, font=("arial", 20, "bold"), fg="#ee666d")
day1_temp.place(x=120, y=280)
day1_cond = Label(root, font=("arial", 15))
day1_cond.place(x=120, y=320)

day2_label = Label(root, text="Day 2", font=("Helvetica", 15, "bold"), fg="white", bg="#1ab5ef")
day2_label.place(x=320, y=250)
day2_temp = Label(root, font=("arial", 20, "bold"), fg="#ee666d")
day2_temp.place(x=320, y=280)
day2_cond = Label(root, font=("arial", 15))
day2_cond.place(x=320, y=320)

day3_label = Label(root, text="Day 3", font=("Helvetica", 15, "bold"), fg="white", bg="#1ab5ef")
day3_label.place(x=520, y=250)
day3_temp = Label(root, font=("arial", 20, "bold"), fg="#ee666d")
day3_temp.place(x=520, y=280)
day3_cond = Label(root, font=("arial", 15))
day3_cond.place(x=520, y=320)

root.mainloop()
