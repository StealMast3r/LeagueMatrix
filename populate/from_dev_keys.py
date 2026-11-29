# python -m populate.from_dev_keys
from dotenv import load_dotenv
load_dotenv()

import time

from riot.api_client import RiotApiClient
from db.conn import get_connection
from db.repo import MatchBacklogRepo

dev_keys = ["RIOT_API_KEY_DEV", "RIOT_API_KEY_DEV_A"]

with get_connection

