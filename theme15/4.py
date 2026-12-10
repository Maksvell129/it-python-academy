from wsgiref import headers

import requests
from requests import Response


class WeatherClient:

    def __init__(self, language: str = "ru") -> None:
        self.language = language

    def get_weather_params(self) -> list:
        return ["temperature_2m", "relative_humidity_2m", "apparent_temperature", "wind_speed_10m"]

    def _request(self, url: str, method:str, params: dict | None = None, data: dict | None = None) -> dict:
        response = requests.request(method, url, params=params, json=data)

        response_data = response.json()

        if response.status_code != 200:
            raise ValueError(f"Ошибка API: {response_data["reason"]}")

        return response_data

    def get_coordinates(self, name: str) -> (float, float):
        response = self._request(
            url="https://geocoding-api.open-meteo.com/v1/search",
            method="GET",
            params={
                "name": name,
                "count": 1,
                "language": self.language,
            }
        )

        if not response.get("results"):
            raise ValueError(f"Населённый пункт {name} не найден")

        return response["results"][0]["latitude"], response["results"][0]["longitude"]


    def get_weather(self, latitude: float, longitude: float, weather_params: list[str] | None = None) -> dict:
        if weather_params is not None:
            for weather in weather_params:
                if weather not in self.get_weather_params():
                    raise ValueError("Неподходящий параметр. (подробнее get_weather_params()")
        else:
            weather_params = self.get_weather_params()

        response = self._request(
            url="https://api.open-meteo.com/v1/forecast",
            method="GET",
            params={
                "latitude": latitude,
                "longitude": longitude,
                "current": weather_params
            }
        )

        result = {}

        for weather in weather_params:
            result[weather] = response["current"][weather]

        return result


city = input("Введите свой город: ")

weather_client = WeatherClient(language="ru")

lat, long = weather_client.get_coordinates(city)
data = weather_client.get_weather(lat, long, )


print(f"Температура {data["temperature_2m"]}, ощущается как {data["apparent_temperature"]}")
