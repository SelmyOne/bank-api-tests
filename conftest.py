from pathlib import Path

from dotenv import load_dotenv

from src.main.api.fixtures.api_fixture import *
from src.main.api.fixtures.object_fixture import *
from src.main.api.fixtures.user_fixture import *


load_dotenv(Path(__file__).with_name(".env"), interpolate=False)
