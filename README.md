# Isolate Fern Images

A Python script that links each fern specimen record to its image file(s) in the herbarium image reference sheet, and flags specimens that have no image.

---

## Files

| | File | Description |
|---|------|-------------|
| **Input** | `extracted_fern_families_no_duplicates.xlsx` | Cleaned fern dataset (ID column: `HIMS_ID`) |
| **Input** | `image_reference.xlsx` | Full image reference sheet (ID column: `HIMS ID`) |
| **Output** | `image_reference_matched_ferns.xlsx` | Image rows that belong to fern specimens |
| **Output** | `fern_families_missing_images.xlsx` | Fern specimen records with no matching image (only created if any are missing) |

## ID normalization

IDs are often stored inconsistently in Excel. The `clean_id()` function converts all of these to the same plain string, `"12216"`:

- `12216` (integer)
- `12216.0` (float)
- `"12216"` (text)
- `"  12216 "` (text with whitespace)

If a value isn't a plain number, non-digit characters are stripped. Blank values and values with no digits are ignored.