import pandas as pd
import re

FERN_FAMILIES_FILE = "extracted_fern_families_no_duplicates.xlsx"
FERN_FAMILIES_ID_COLUMN = "HIMS_ID"

IMAGE_REFERENCE_FILE = "image_reference.xlsx"
IMAGE_REFERENCE_ID_COLUMN = "HIMS ID"

OUTPUT_FILE = "image_reference_matched_ferns.xlsx"
MISSING_IDS_OUTPUT_FILE = "fern_families_missing_images.xlsx"


def clean_id(value):
    """
    Normalize an ID value to a plain integer-style string, so that the same
    ID matches regardless of how it was stored (e.g. 12216, 12216.0, "12216",
    or "  12216 " all become "12216"). Falls back to stripping non-digit
    characters only if the value isn't a straightforward number. Returns
    None for blank/NaN values or values with no digits at all.
    """
    if pd.isna(value):
        return None

    try:
        number = float(value)
        return str(int(number)) if number.is_integer() else str(number)
    except (ValueError, TypeError):
        pass

    digits = re.sub(r"\D", "", str(value))
    return str(int(digits)) if digits else None


fern_df = pd.read_excel(FERN_FAMILIES_FILE)
image_df = pd.read_excel(IMAGE_REFERENCE_FILE)

fern_ids_clean = fern_df[FERN_FAMILIES_ID_COLUMN].apply(clean_id)
image_ids_clean = image_df[IMAGE_REFERENCE_ID_COLUMN].apply(clean_id)

fern_ids = set(fern_ids_clean.dropna())

is_match = image_ids_clean.isin(fern_ids)
matched_df = image_df[is_match]

matched_ids_found = set(image_ids_clean[is_match])
missing_ids = fern_ids - matched_ids_found

matched_df.to_excel(OUTPUT_FILE, index=False)

print(f"Fern specimens to match: {len(fern_ids)}")
print(f"Image reference rows matched: {len(matched_df)}")
print(f"Unique HIMS IDs matched: {len(matched_ids_found)}")

if missing_ids:
    missing_df = fern_df[fern_ids_clean.isin(missing_ids)]
    missing_df.to_excel(MISSING_IDS_OUTPUT_FILE, index=False)
    print(f"\n{len(missing_ids)} HIMS ID(s) from the fern families file had no matching image(s).")
    print(f"Saved missing records to: {MISSING_IDS_OUTPUT_FILE}")

print(f"Saved matched images to: {OUTPUT_FILE}")
