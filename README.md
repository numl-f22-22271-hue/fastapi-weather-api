# City Weather API

A FastAPI project that finds a city through Open-Meteo and displays its current weather.

## MVC Structure

- `main.py`: starts FastAPI
- `app/models/weather.py`: weather data and API calls
- `app/views/index.html`: frontend
- `app/controllers/weather.py`: routes

## Install

```powershell
python -m pip install -r requirements.txt
```

## Run

From the `WeatherAPI` folder:

```powershell
python -m uvicorn main:app --reload
```

Open the frontend at `http://127.0.0.1:8000/` and Swagger at
`http://127.0.0.1:8000/docs`.

## Test

From `C:\Users\DELL\Desktop\FasAPI`:

```powershell
python -m pytest WeatherAPI/tests
```
