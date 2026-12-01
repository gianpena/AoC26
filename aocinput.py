import requests, os
from pathlib import Path
from dotenv import load_dotenv

ENV_PATH = Path(__file__).resolve().parent / '.env'
load_dotenv(dotenv_path=ENV_PATH)

class AOCInput:
    def __init__(self, year, day, actual=True):
        self.year = year
        self.day = day
        self.url = f'https://adventofcode.com/{year}/day/{day}/input'
        self.actual = actual

    def lines(self):
        if not self.actual:
            with open('./input', 'r') as f:
                for line in f:
                    yield line.strip()
        else:
            cookie = os.getenv("AOC_COOKIE")
            if not cookie:
                raise EnvironmentError("AOC_COOKIE not set in environment or .env")
            cookie = cookie.removeprefix("session=")
            response = requests.get(self.url, headers={'Cookie': f'session={cookie}'})
            if response.status_code != 200:
                raise ConnectionError(f'{response.status_code} Something went wrong getting input.')

            for line in response.iter_lines(decode_unicode=True):
                yield line.strip()