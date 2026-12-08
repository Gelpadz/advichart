# Narrative Report 3: Functional Implementation

**Project:** AdviChart — OOP Final Project  
**Group:** DS2C-G8  
**Leader:** Angelo T. Paderan  
**Members:** Raphy B. Anay, Kearby D. Obedencio, Athena Andrea Omandam, Dolly B. Rances  
**Verification date:** December 9, 2026 (Philippine time)

## Progress and implementation

During Phase 3, our group focused on making AdviChart work beyond its initial class design. We developed a Python library that examines a pandas DataFrame, identifies its column types and missing values, recommends suitable charts, and draws the highest-ranked chart. We used the ColumnInfo and DataProfile classes to describe the data, Recommendation to store suggestions, and ChartAdvisor to connect the different parts. The four chart classes inherit from BaseChart and have their own ways of drawing and scoring charts.

We also worked on useful methods such as summary(), columns_of_kind(), recommend(), explain(), auto_plot(), save(), and register_chart(). These methods help users get results without writing the plotting code themselves. The current new_main branch does not have a separate utils.py module, so standalone helper functions are still an item to consider before submission.

## Testing and outputs

The current branch was checked at [commit 37d711c](https://github.com/Gelpadz/advichart/commit/37d711c2936ba65ac0134673f70148b8df399940). Its consolidated test file contains 51 cases. A local copy reconstructed from the branch and checked against Git blob hashes was tested using Python 3.13.5, pandas 2.2.3 and Matplotlib 3.10.8. The test suite checks column profiling, scores, invalid inputs, class interactions, chart creation and custom chart registration.

```text
$ python -m pytest -q
................................................... [100%]
51 passed in 0.57s
```

The demonstration ran successfully and saved three actual PNG files:

| Sample dataset | Recommended chart | Score |
|---|---|---:|
| Monthly sales | Line chart | 0.95 |
| Student scores by section | Bar chart | 0.90 |
| Heights with one missing value | Histogram | 0.67 |

Additional checks showed that duplicate column names cause an AttributeError, infinite values can cause a histogram ValueError, and a column containing only missing values can still receive a positive recommendation. These cases need further testing and validation; the 51 passing tests do not mean that every possible input is covered.

## Challenges and reflection

One of the hardest parts was coordinating changes among group members. We were still learning GitHub, especially how branches, commits and pull requests worked. At times we placed changes directly in main instead of using a separate branch, which made it difficult to know which version contained the correct code. Communication was also challenging because we needed to keep track of what everyone was changing and which files were already updated. This caused extra checking and rework.

We realized that finishing our own assigned code was not enough; all the classes needed to work together. Testing helped us see the difference between code that looks correct and code that actually runs. Moving forward, we want to communicate changes before uploading, work on separate branches, and check the complete project before merging. The remaining input-validation issues and standalone helpers are areas for improvement.

**Evidence:** [Tests](https://github.com/Gelpadz/advichart/blob/37d711c2936ba65ac0134673f70148b8df399940/tests/test_advichart.py) · [Demo](https://github.com/Gelpadz/advichart/blob/37d711c2936ba65ac0134673f70148b8df399940/demo.py). The Word report contains charts generated during the local run.
