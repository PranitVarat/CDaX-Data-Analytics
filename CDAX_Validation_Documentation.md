
# CDAX Automated Data Validation and Reconciliation

## 1. Project Objective
Develop a Python-based framework to validate CDAX source data, identify data quality issues, validate relationships, and generate error reports.

## 2. Tools Used
- Python
- Pandas
- Jupyter Notebook
- Pytest
- Excel

## 3. Validations Implemented
- Missing value detection
- Duplicate record detection
- Duplicate primary key detection
- Foreign key validation
- Purchase date validation

## 4. Reconciliation
- Registration records: 3
- Purchase records: 5
- Enrollment data: Not Available
- Payment data: Not Available

Enrollment and payment reconciliation remain unverified because separate source datasets were not provided.

## 5. KPI Source Calculations
- Registrations: 3
- Active Students: 3
- Paid Students: 3
- Learning Hours: 0.490833
- Active Streak Users: 1
- Course Completion: 10%
- DAU: 1
- Feature Adoption: 33.33%
- Recording Usage: 33.33%
- Course Engagement: 0.163611 hours

Dashboard comparison is pending actual Power BI dashboard values.

## 6. Severity Summary
- Critical: 0
- High: 2
- Medium: 12
- Low: 0

## 7. Automated Testing
Five pytest test cases were executed successfully.

Test result: 5 passed.

## 8. Generated Reports
- Automated_Validation_Error_Report.csv
- Reconciliation_Report.csv
- KPI_Source_Validation_Report.csv
- Final_Severity_Error_Report.csv
- Severity_Summary.csv

## 9. Data Limitations
- Enrollment dataset unavailable.
- Payment transaction dataset unavailable.
- Power BI dashboard values not supplied for comparison.
- Missing KPI Data Source metadata requires clarification.

## 10. Conclusion
The Python validation script and five automated tests are working successfully on the available CDAX sample dataset. Further validation requires the missing source datasets and actual dashboard KPI values.
