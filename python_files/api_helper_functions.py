import requests
from datetime import datetime, date
import database_helper_functions as db
import logging

logger = logging.getLogger(__name__)

def call_api(country: str) -> dict:
    """
    Calls weather API.

    Args:
        country: Name of location.

    Returns:
        Weather Data as a dictionary.

    """
    if country is None or country.strip() == "":
        raise ValueError("function does not accept empty string or null value")

    url = f"https://weather.visualcrossing.com/VisualCrossingWebServices/rest/services/timeline/{country}?unitGroup=metric"

    try:
        # Send the GET request with a 10-second timeout
        response = requests.get(url, timeout=10)

        # Raise an exception for HTTP errors (4xx or 5xx)
        response.raise_for_status()

        # Parse and print the JSON data
        data = response.json()
        return data

    except requests.exceptions.HTTPError as http_err:
        return {"errormessage": f"HTTP error occurred: {http_err}"}
    except requests.exceptions.RequestException as err:
        return {"errormessage": f"Request Failed: {err}"}



def process_country(database_name: str, database_server: str, country: str, loc_id: int) -> None:
    """
    Retrieve weather data for a country and insert today's weather
    conditions into the database.

    Args:
        country: Country or location used to retrieve weather data.
        loc_id: Location ID associated with the weather record.

    Returns:
        None
    """

    try:
        weather_data = call_api(country)

        if not isinstance(weather_data, dict):
            raise ValueError("Invalid weather API response.")

        items = weather_data.get("days", [])

        if isinstance(items, dict):
            items = [items]

        if not isinstance(items, list):
            raise ValueError("Weather days must be a list or dictionary.")

        today = date.today().isoformat()

        weather_columns = [
            "tempmax",
            "tempmin",
            "temp",
            "feelslikemax",
            "feelslikemin",
            "feelslike",
            "humidity",
            "windspeed",
            "conditions"
        ]

        weather_item = next(
            (
                item for item in items
                if isinstance(item, dict)
                and item.get("datetime") == today
            ),
            None
        )

        if weather_item is None:
            logger.warning("No weather data found for %s on %s", country, today)
            return

        columns = [
            "location_id",
            "longitude",
            "latitude",
            "timezone",
            "date_read"
        ]

        values = [
            loc_id,
            weather_data.get("longitude"),
            weather_data.get("latitude"),
            weather_data.get("timezone"),
            today
        ]

        for column in weather_columns:
            if column in weather_item:
                columns.append(column)
                values.append(weather_item[column])

        column_sql = ", ".join(f"[{column}]" for column in columns)
        placeholders = ", ".join("?" for _ in values)

        insert_sql = f"""
            INSERT INTO [location].[tbl_weather_conditions]
            ({column_sql})
            VALUES ({placeholders});
        """

        db.execute_non_query(
            database_name,
            database_server,
            insert_sql,
            values
        )

        logger.info("Weather data inserted successfully for %s", country)

    except (KeyError, ValueError):
        logger.exception("Invalid weather data for %s", country)
        raise

    except Exception:
        logger.exception("Failed to process weather data for %s", country)
        raise

def process_all_countries(
    database_name: str,
    database_server: str,
    sql_script: str
) -> None:
    data = db.execute_sql(database_name, database_server, sql_script)

    for country in data:
        process_country(database_name, database_server, country["country"],country["location_id"])