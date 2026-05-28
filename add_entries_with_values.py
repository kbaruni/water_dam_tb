import pandas as pd

# Read CSV file
df = pd.read_csv(r"C:\Users\dell\OneDrive - csir.co.za\Desktop\Functions\Outputs\dams_updated.csv")

# Normalize column names to simplify access
df.columns = [c.strip().lower().replace(' ', '_') for c in df.columns]

def _find_col(*candidates):
    for c in candidates:
        if c in df.columns:
            return c
    return None

col_district = _find_col('district', 'district_id')
col_municipality = _find_col('local_municipality', 'municipality_id', 'municipality')
col_province = _find_col('province', 'province_id')
col_dam_id = _find_col('dam_id', 'id')

if col_dam_id is None or col_province is None:
    raise SystemExit('Required columns not found in CSV: dam_id and province')

# Generate SQL updates
for index, row in df.iterrows():
    # Province (required)
    prov_val = row[col_province]
    if pd.isna(prov_val):
        continue
    province_id = int(prov_val)

    # District (optional)
    district_id = 'NULL'
    if col_district and not pd.isna(row[col_district]):
        try:
            district_id = int(row[col_district])
        except Exception:
            district_id = 'NULL'

    # Municipality (optional)
    municipality_id = 'NULL'
    if col_municipality and not pd.isna(row[col_municipality]):
        try:
            municipality_id = int(row[col_municipality])
        except Exception:
            municipality_id = 'NULL'

    if pd.isna(row[col_dam_id]):
        continue
    try:
        dam_id_val = int(row[col_dam_id])
    except Exception:
        continue

    sql = f"""
UPDATE dams
SET
    province_id = {province_id},
    district_id = {district_id},
    municipality_id = {municipality_id}
WHERE dam_id = {dam_id_val};
"""

    print(sql)
