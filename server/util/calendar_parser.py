import requests
import pandas as pd
from ics import Calendar

def fetch_and_parse_ical(url: str) -> str:
    # 1. Download the file
    response = requests.get(url)
    response.raise_for_status()  # Raises error if download fails
    
    # 2. Parse the calendar
    c = Calendar(response.text)
    
    event_data = []
    for event in c.events:
        # handle None types safely before splitting strings
        name = event.name if event.name else ""
        location = event.location if event.location else ""
        
        event_data.append({
            'DTSTART': event.begin.datetime,
            'DTEND': event.end.datetime,
            'SUMMARY': name.split(' ')[0] if name else "",
            'LOCATION': location
        })

    df = pd.DataFrame(event_data)
    
    if df.empty:
        return df.to_csv(index=False)

    # 3. Remove items that don't have a location
    df = df[df['LOCATION'] != '']

    # 4. Sort by datetime
    df['DTSTART'] = pd.to_datetime(df['DTSTART'])
    df = df.sort_values(by='DTSTART').reset_index(drop=True)

    # 5. Return as CSV string
    return df.to_csv(index=False)