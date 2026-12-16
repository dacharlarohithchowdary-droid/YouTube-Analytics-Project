# Member 2 – YouTube Data Preprocessing Report

## 1. Aim
To independently preprocess the Indian YouTube trending videos dataset and export a separate cleaned CSV for the YouTube Analytics Project.

## 2. Input files
- `INvideos.csv.zip` (contains `INvideos.csv`)
- `IN_category_id.json`

## 3. Dataset summary

| Measure | Result |
|---|---:|
| Original rows | 37,352 |
| Original columns | 16 |
| Exact duplicate rows detected | 4,263 |
| Rows after exact duplicate removal | 33,089 |
| Final rows | 33,089 |
| Final columns (including category encoding) | 34 |

## 4. Missing values

The original dataset contained 561 missing cells. The only column with missing values was `description` (561 values). Missing descriptions were replaced with an empty string because description is optional text. No other original columns had missing values.

Final missing cells: **0**.

## 5. Duplicate handling

The dataset contained **4,263 exact duplicate rows**. These were removed with Pandas `drop_duplicates()`. Repeated `video_id` values were not automatically removed because the same video may appear in the trending dataset on multiple dates.

Final exact duplicate rows: **0**.

## 6. Outlier detection and treatment

The IQR method was used for `views`, `likes`, `dislikes`, and `comment_count`. Values below Q1 − 1.5 × IQR or above Q3 + 1.5 × IQR were flagged.

| Column | Flagged outliers | Lower fence | Upper fence |
|---|---:|---:|---:|
| views | 3,784 | -816,235.50 | 1,660,976.50 |
| likes | 5,033 | -16,049.00 | 28,847.00 |
| dislikes | 3,958 | -1,153.00 | 2,183.00 |
| comment_count | 4,277 | -1,573.50 | 2,814.50 |

**Treatment:** flagged values were retained. YouTube engagement metrics are naturally skewed, and unusually high views or likes can be genuine viral-video activity. Automatically deleting or capping these records could remove important information. Outlier counts are diagnostic flags, not proof of errors.

No negative values were found in the four engagement columns in the supplied dataset.

## 7. Data types and category mapping

- `trending_date` was parsed using the source format `YY.DD.MM`.
- `publish_time` was parsed as a UTC datetime.
- `category_id` and engagement columns were kept numeric.
- The three boolean flags were converted to compact 0/1 integer indicators.
- `category_id` was mapped to `category_name` using `IN_category_id.json`.
- Unmapped category IDs were labelled `Unknown` rather than discarded.

## 8. Encoding

One-hot encoding was applied to `category_name` using Pandas `get_dummies()`. The original `category_id` and readable `category_name` columns were retained. High-cardinality/free-text fields such as channel title, video title, tags and description were not one-hot encoded.

## 9. Final validation and output

- Final rows: **33,089**
- Final exact duplicates: **0**
- Final missing cells: **0**
- CSV export: `member2_cleaned_youtube.csv`

## 10. Conclusion

The preprocessing steps were performed independently on the original dataset. Exact duplicate rows were removed, optional missing descriptions were handled, dates and flags were converted, category names were mapped and encoded, and engagement outliers were documented without deleting potentially genuine viral videos. The original project files and Member 1's work were not modified.
