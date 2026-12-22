import logging
import os
from pathlib import Path
from dotenv import load_dotenv
import api_helper_functions as api



# Get the directory containing this Python script
BASE_DIR = Path(__file__).resolve().parent

# Define log file path
logfilepath = BASE_DIR / "weather_etl.log"

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
    handlers=[
        logging.FileHandler(logfilepath, encoding="utf-8"),
        logging.StreamHandler()
    ]
)

logger = logging.getLogger(__name__)



if __name__ == "__main__":

	# Load environment variables
	load_dotenv(BASE_DIR / ".env")

	# Retrieve database configuration
	DB_SERVER = os.getenv("DB_SERVER")
	DB_NAME = os.getenv("DB_NAME")

	logger.info("Weather ETL process started.")

	api.process_all_countries(
	    DB_NAME,
	    DB_SERVER,
	    "SELECT location_id, country FROM location.tbl_locations"
	)