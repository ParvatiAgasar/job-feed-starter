# Notes

- Fixed city alias matching to ignore letter case.
- Fixed experience parsing to select the lowest number.
- Fixed duplicate detection to ignore case differences.
- Normalized city names before duplicate detection.
- Added search by city and job title.
- Added fresher-only filtering.
- Sorted search results by newest posting date.
- Created a Flask GET /jobs API endpoint.
- Kept the original tests unchanged.
- No existing functionality was intentionally removed.