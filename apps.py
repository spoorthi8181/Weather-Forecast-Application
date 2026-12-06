
import streamlit as st
import requests

# Application title
st.set_page_config(
    page_title="Weather Forecast App",
    page_icon="🌦️",
    layout="centered"
)

st.title("🌦️ Weather Forecast Application")
st.write("Check the current weather of any city!")

# City input
city = st.text_input("🏙️ Enter City Name")

# Weather descriptions and emojis
weather_codes = {
    0: ("Sunny", "☀️"),
    1: ("Mostly Sunny", "🌤️"),
    2: ("Partly Cloudy", "⛅"),
    3: ("Cloudy", "☁️"),
    45: ("Foggy", "🌫️"),
    48: ("Foggy", "🌫️"),
    51: ("Light Drizzle", "🌦️"),
    53: ("Drizzle", "🌦️"),
    55: ("Heavy Drizzle", "🌧️"),
    56: ("Freezing Drizzle", "🌧️"),
    57: ("Freezing Drizzle", "🌧️"),
    61: ("Light Rain", "🌧️"),
    63: ("Moderate Rain", "🌧️"),
    65: ("Heavy Rain", "⛈️"),
    66: ("Freezing Rain", "🌧️"),
    67: ("Heavy Freezing Rain", "🌧️"),
    71: ("Snow", "❄️"),
    73: ("Snowfall", "🌨️"),
    75: ("Heavy Snow", "❄️"),
    77: ("Snow Grains", "🌨️"),
    80: ("Rain Showers", "🌦️"),
    81: ("Rain Showers", "🌧️"),
    82: ("Heavy Rain Showers", "⛈️"),
    85: ("Snow Showers", "🌨️"),
    86: ("Heavy Snow Showers", "❄️"),
    95: ("Thunderstorm", "⛈️"),
    96: ("Thunderstorm with Hail", "⛈️"),
    99: ("Heavy Thunderstorm", "⛈️")
}

# Search button
if st.button("🔍 Get Weather"):

    if city.strip():

        try:
            # Step 1: Get city coordinates
            geo_url = "https://geocoding-api.open-meteo.com/v1/search"

            geo_params = {
                "name": city.strip(),
                "count": 1,
                "language": "en",
                "format": "json"
            }

            geo_response = requests.get(
                geo_url,
                params=geo_params,
                timeout=10
            )

            geo_response.raise_for_status()
            geo_data = geo_response.json()

            if not geo_data.get("results"):
                st.error("❌ City not found! Try another city.")

            else:
                location = geo_data["results"][0]

                latitude = location["latitude"]
                longitude = location["longitude"]

                # Step 2: Get weather information
                weather_url = "https://api.open-meteo.com/v1/forecast"

                weather_params = {
                    "latitude": latitude,
                    "longitude": longitude,
                    "current": [
                        "temperature_2m",
                        "relative_humidity_2m",
                        "apparent_temperature",
                        "wind_speed_10m",
                        "weather_code"
                    ],
                    "timezone": "auto"
                }

                weather_response = requests.get(
                    weather_url,
                    params=weather_params,
                    timeout=10
                )

                weather_response.raise_for_status()
                weather_data = weather_response.json()

                current = weather_data["current"]

                # Step 3: Get weather description
                code = current["weather_code"]

                description, icon = weather_codes.get(
                    code,
                    ("Unknown Weather", "🌍")
                )

                # Step 4: Display weather
                st.subheader(
                    f"📍 Weather in {location['name']}, "
                    f"{location.get('country', '')}"
                )

                st.markdown(
                    f"<h1 style='text-align:center;'>{icon}</h1>",
                    unsafe_allow_html=True
                )

                st.markdown(
                    f"<h2 style='text-align:center;'>{description}</h2>",
                    unsafe_allow_html=True
                )

                st.metric(
                    "🌡️ Temperature",
                    f"{current['temperature_2m']} °C"
                )

                st.metric(
                    "🤗 Feels Like",
                    f"{current['apparent_temperature']} °C"
                )

                st.metric(
                    "💧 Humidity",
                    f"{current['relative_humidity_2m']} %"
                )

                st.metric(
                    "💨 Wind Speed",
                    f"{current['wind_speed_10m']} km/h"
                )

                st.caption(
                    f"🕒 Last updated: {current['time']}"
                )

        except requests.RequestException:
            st.error(
                "Unable to connect to the weather service. "
                "Please check your internet connection."
            )

        except (KeyError, ValueError, IndexError):
            st.error("Unable to process weather information.")

    else:
        st.warning("⚠️ Please enter a city name!")
