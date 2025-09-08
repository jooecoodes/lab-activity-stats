import os
import requests

CSV_URL = "https://earthquake.usgs.gov/fdsnws/event/1/query.csv?format=csv&limit=1000&orderby=time"
OUT_CSV = "earthquakes_1000.csv"

def main():
    if os.path.exists(OUT_CSV):
        print(f"{OUT_CSV} already exists, skipping download.")
        return

    print("Downloading CSV from USGS...")
    resp = requests.get(CSV_URL, timeout=30)
    resp.raise_for_status()

    with open(OUT_CSV, "w", encoding="utf-8") as f:
        f.write(resp.text)

    print(f"Downloaded and saved to {OUT_CSV}")

if __name__ == "__main__":
    main()
