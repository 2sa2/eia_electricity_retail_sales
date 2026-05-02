import json
import requests
from datetime import datetime
from dateutil.relativedelta import relativedelta
import time
import pandas as pd

key = dbutils.secrets.get(scope="eia", key="eia-v2")

max_retries = 5
retry_delay = 5
page_size = 5000
offset = 0
table_name = 'eia_electricity_retail_sales'
table_initialized = False

try:
    while True:
        url = (
            f'https://api.eia.gov/v2/electricity/retail-sales/data'
            f'?api_key={key}'
            f'&frequency=monthly'
            f'&data[0]=revenue&data[1]=sales&data[2]=price&data[3]=customers'
            f'&offset={offset}'
            f'&length={page_size}'
        )
        print(f'fetching records {offset} to {offset + page_size}')

        for attempt in range(1, max_retries + 1):
            try:
                response = requests.get(url)
                response.raise_for_status()
                break
            except requests.exceptions.RequestException as e:
                if attempt < max_retries:
                    print(f'Request failed with error: {e}. Retrying in {retry_delay} seconds...')
                    time.sleep(retry_delay)
                else:
                    print(f'Max attempts reached at offset {offset}')
                    raise

        data = response.json()
        records = data.get('response', {}).get('data', [])
        total = data.get('response', {}).get('total', 0)

        print(f'fetched {len(records)} records, total available: {total}')

        if records:
            # convert to pandas first to handle None/null columns
            pdf = pd.DataFrame(records)

            # convert all columns to string to avoid type inference issues
            # adjust if you want to keep specific types
            for col in pdf.columns:
                pdf[col] = pdf[col].astype(str).replace('None', None).replace('nan', None)

            df = spark.createDataFrame(pdf)

            if not table_initialized:
                df.write.mode('overwrite').saveAsTable(table_name)
                table_initialized = True
                print(f'table created/overwritten with first {len(records)} records')
            else:
                df.write.mode('append').saveAsTable(table_name)
                print(f'appended {len(records)} records, total written so far: {offset + len(records)}')
        else:
            print(f'no records returned at offset {offset}, stopping')
            break

        # stop if we have fetched everything
        if offset + len(records) >= int(total):
            print(f'all {total} records fetched')
            break

        offset += page_size
        time.sleep(3)

except Exception as e:
    print(f'error at offset {offset}: {e}')
    print(f'last successful offset was {offset - page_size}')
