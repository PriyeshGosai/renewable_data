# re_profiles

Hourly renewable energy capacity factor profiles for a full year (8 760 snapshots).

## Install

```bash
pip install git+https://github.com/priyeshgosai/renewable_data.git
```

## Usage

```python
from re_profiles import wind, solar

df_wind  = wind()   # pd.DataFrame  – columns: ['wind']
df_solar = solar()  # pd.Series     – name: 'solar'
```

Both are indexed by `snapshot` (integers 0 – 8 759, one per hour).

## Data

| Column  | Type    | Description                        |
|---------|---------|------------------------------------|
| wind    | float   | Wind capacity factor (0 – 1)       |
| solar   | float   | Solar capacity factor (0 – 1)      |
