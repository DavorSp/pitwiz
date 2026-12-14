from pathlib import Path

import fastf1

cache_dir = Path("data/fastf1_cache")
cache_dir.mkdir(parents=True, exist_ok=True)
fastf1.Cache.configure(cache_dir=cache_dir)

session = fastf1.get_session(2021, 7, "Q")
session.load()
lap = session.laps.pick_fastest()
car = lap.get_car_data()
pos_data = lap.get_pos_data()
print(len(car), list(car.columns))
print(car["SessionTime"].head(10))
print("pos_data:", pos_data)
