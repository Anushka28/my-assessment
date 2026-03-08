"""
The database loan.db consists of 5 tables:
   1. customers - table containing customer data
   2. loans - table containing loan data pertaining to customers
   3. credit - table containing credit and creditscore data pertaining to customers
   4. repayments - table containing loan repayment data pertaining to customers
   5. months - table containing month name and month ID data

You are required to make use of your knowledge in SQL to query the database object (saved as loan.db) and return the requested information.
Simply fill in the vacant space wrapped in triple quotes per question (each function represents a question)

NOTE:
The database will be reset when grading each section. Any changes made to the database in the previous `SQL` section can be ignored.
Each question in this section is isolated unless it is stated that questions are linked.
Remember to clean your data

"""


def question_1():
    """
    Make use of a JOIN to find the `AverageIncome` per `CustomerClass`
    """

    qry = """
    SELECT 
        cred.CustomerClass, 
        AVG(cust.Income) AS AverageIncome
    FROM customers cust
    JOIN credit cred ON cust.CustomerID = cred.CustomerID
    GROUP BY cred.CustomerClass;
    """

    return qry


def question_2():
    """
    Make use of a JOIN to return a breakdown of the number of 'RejectedApplications' per 'Province'.
    Ensure consistent use of either the abbreviated or full version of each province, matching the format found in the customer table.
    """

    qry = """
    SELECT 
        cust.Region AS Province, 
        COUNT(loan.CustomerID) AS RejectedApplications
    FROM customers cust
    JOIN loans loan ON cust.CustomerID = loan.CustomerID
    WHERE loan.ApprovalStatus = 'Rejected'
    GROUP BY cust.Region;
    """

    return qry


def question_3():
    """
    Making use of the `INSERT` function, create a new table called `financing` which will include the following columns:
    `CustomerID`,`Income`,`LoanAmount`,`LoanTerm`,`InterestRate`,`ApprovalStatus` and `CreditScore`

    Do not return the new table, just create it.
    """

    # Create new table with its schema; Then insert rows by pulling required values from other tables
    qry = """
    CREATE TABLE financing (
        CustomerID INTEGER,
        Income INTEGER,
        LoanAmount INTEGER,
        LoanTerm INTEGER,
        InterestRate FLOAT,
        ApprovalStatus VARCHAR,
        CreditScore INTEGER
    );
    
    INSERT INTO financing (CustomerID, Income, LoanAmount, LoanTerm, InterestRate, ApprovalStatus, CreditScore)
    SELECT 
        cust.CustomerID, 
        cust.Income, 
        loan.LoanAmount, 
        loan.LoanTerm, 
        loan.InterestRate, 
        loan.ApprovalStatus,
        cred.CreditScore
    FROM customers cust
    JOIN loans loan ON cust.CustomerID = loan.CustomerID
    JOIN credit cred ON cust.CustomerID = cred.CustomerID;
    """

    return qry


# Question 4 and 5 are linked


def question_4():
    """
    Using a `CROSS JOIN` and the `months` table, create a new table called `timeline` that sumarises Repayments per customer per month.
    Columns should be: `CustomerID`, `MonthName`, `NumberOfRepayments`, `AmountTotal`.
    Repayments should only occur between 6am and 6pm London Time.
    Null values to be filled with 0.

    Hint: there should be 12x CustomerID = 1.
    """

    # Cross join ensures that there exists a CustomerID record for every month, i.e. a customer appears exactly 12 times (once a month)
    # We then left join on repayments to preserve rows for customers who missed a payment, coalesce then resolves this by replacing null entries with 0
    # We then filter based on the time constraint in London time
    qry = """
    CREATE TABLE timeline AS
    SELECT 
        c.CustomerID, 
        m.MonthName,
        COUNT(r.RepaymentID) AS NumberOfRepayments,
        COALESCE(SUM(r.Amount), 0) AS AmountTotal
    FROM customers c
    CROSS JOIN months m
    LEFT JOIN repayments r ON c.CustomerID = r.CustomerID 
        AND m.MonthName = STRFTIME(r.RepaymentDate, '%B') 
        AND EXTRACT(HOUR FROM (r.RepaymentDate AT TIME ZONE 'Europe/London')) >= 6
        AND EXTRACT(HOUR FROM (r.RepaymentDate AT TIME ZONE 'Europe/London')) < 18
    GROUP BY 
        c.CustomerID, 
        m.MonthName;
    """

    return qry


def question_5():
    """
    Make use of conditional aggregation to pivot the `timeline` table such that the columns are as follows:
    `CustomerID`, `JanuaryRepayments`, `JanuaryTotal`,...,`DecemberRepayments`, `DecemberTotal`,...etc
    MonthRepayments columns (e.g JanuaryRepayments) should be integers

    Hint: there should be 1x CustomerID = 1
    """

    qry = """
    SELECT 
        CustomerID,
        -- January
        CAST(SUM(CASE WHEN MonthName = 'January' THEN NumberOfRepayments ELSE 0 END) AS INTEGER) AS JanuaryRepayments,
        SUM(CASE WHEN MonthName = 'January' THEN AmountTotal ELSE 0 END) AS JanuaryTotal,
        
        -- February
        CAST(SUM(CASE WHEN MonthName = 'February' THEN NumberOfRepayments ELSE 0 END) AS INTEGER) AS FebruaryRepayments,
        SUM(CASE WHEN MonthName = 'February' THEN AmountTotal ELSE 0 END) AS FebruaryTotal,
        
        -- March
        CAST(SUM(CASE WHEN MonthName = 'March' THEN NumberOfRepayments ELSE 0 END) AS INTEGER) AS MarchRepayments,
        SUM(CASE WHEN MonthName = 'March' THEN AmountTotal ELSE 0 END) AS MarchTotal,
        
        -- April
        CAST(SUM(CASE WHEN MonthName = 'April' THEN NumberOfRepayments ELSE 0 END) AS INTEGER) AS AprilRepayments,
        SUM(CASE WHEN MonthName = 'April' THEN AmountTotal ELSE 0 END) AS AprilTotal,
        
        -- May
        CAST(SUM(CASE WHEN MonthName = 'May' THEN NumberOfRepayments ELSE 0 END) AS INTEGER) AS MayRepayments,
        SUM(CASE WHEN MonthName = 'May' THEN AmountTotal ELSE 0 END) AS MayTotal,
        
        -- June
        CAST(SUM(CASE WHEN MonthName = 'June' THEN NumberOfRepayments ELSE 0 END) AS INTEGER) AS JuneRepayments,
        SUM(CASE WHEN MonthName = 'June' THEN AmountTotal ELSE 0 END) AS JuneTotal,
        
        -- July
        CAST(SUM(CASE WHEN MonthName = 'July' THEN NumberOfRepayments ELSE 0 END) AS INTEGER) AS JulyRepayments,
        SUM(CASE WHEN MonthName = 'July' THEN AmountTotal ELSE 0 END) AS JulyTotal,
        
        -- August
        CAST(SUM(CASE WHEN MonthName = 'August' THEN NumberOfRepayments ELSE 0 END) AS INTEGER) AS AugustRepayments,
        SUM(CASE WHEN MonthName = 'August' THEN AmountTotal ELSE 0 END) AS AugustTotal,
        
        -- September
        CAST(SUM(CASE WHEN MonthName = 'September' THEN NumberOfRepayments ELSE 0 END) AS INTEGER) AS SeptemberRepayments,
        SUM(CASE WHEN MonthName = 'September' THEN AmountTotal ELSE 0 END) AS SeptemberTotal,
        
        -- October
        CAST(SUM(CASE WHEN MonthName = 'October' THEN NumberOfRepayments ELSE 0 END) AS INTEGER) AS OctoberRepayments,
        SUM(CASE WHEN MonthName = 'October' THEN AmountTotal ELSE 0 END) AS OctoberTotal,
        
        -- November
        CAST(SUM(CASE WHEN MonthName = 'November' THEN NumberOfRepayments ELSE 0 END) AS INTEGER) AS NovemberRepayments,
        SUM(CASE WHEN MonthName = 'November' THEN AmountTotal ELSE 0 END) AS NovemberTotal,
        
        -- December
        CAST(SUM(CASE WHEN MonthName = 'December' THEN NumberOfRepayments ELSE 0 END) AS INTEGER) AS DecemberRepayments,
        SUM(CASE WHEN MonthName = 'December' THEN AmountTotal ELSE 0 END) AS DecemberTotal
    
    FROM 
        timeline
    GROUP BY 
        CustomerID;
    """

    return qry


# QUESTION 6 and 7 are linked, Do not be concerned with timezones or repayment times for these question.


def question_6():
    """
    The `customers` table was created by merging two separate tables: one containing data for male customers and the other for female customers.
    Due to an error, the data in the age columns were misaligned in both original tables, resulting in a shift of two places upwards in
    relation to the corresponding CustomerID.

    Create a table called `corrected_customers` with columns: `CustomerID`, `Age`, `CorrectedAge`, `Gender`
    Utilize a window function to correct this mistake in the new `CorrectedAge` column.
    Null values can be input manually - i.e. values that overflow should loop to the top of each gender.

    Also return a result set for this table (ie SELECT * FROM corrected_customers)
    """

    # LEAD(Age, 2) looks two rows ahead. Since the data is shifted "upwards," the value that should be at ID 1 is currently sitting at ID 3. LEAD pulls that value back where it belongs
    # Partition by genger treats the Male and Female data as two separate lists
    # Order by CustomerID ensures the window function processes the rows in the same order they were originally misaligned
    qry = """
    CREATE TABLE corrected_customers AS
    SELECT 
        CustomerID, 
        Age,
        COALESCE(
            LEAD(Age, 2) OVER (PARTITION BY Gender ORDER BY CustomerID),
            FIRST_VALUE(Age) OVER (PARTITION BY Gender ORDER BY CustomerID ASC ROWS BETWEEN UNBOUNDED PRECEDING AND UNBOUNDED FOLLOWING)
        ) AS CorrectedAge,
        Gender
    FROM customers;
    
    SELECT * FROM corrected_customers;
    """

    return qry


def question_7():
    """
    Create a column in corrected_customers called 'AgeCategory' that categorizes customers by age.
    Age categories should be as follows:
        - `Teen`: CorrectedAge < 20
        - `Young Adult`: 20 <= CorrectedAge < 30
        - `Adult`: 30 <= CorrectedAge < 60
        - `Pensioner`: CorrectedAge >= 60

    Make use of a windows function to assign a rank to each customer based on the total number of repayments per age group. Add this into a "Rank" column.
    The ranking should not skip numbers in the sequence, even when there are ties, i.e. 1,2,2,2,3,4 not 1,2,2,2,5,6
    Customers with no repayments should be included as 0 in the result.

    Return columns: `CustomerID`, `Age`, `CorrectedAge`, `Gender`, `AgeCategory`, `Rank`
    """

    # DENSE_RANK() to ensure the sequence doesn't skip
    # partition by AgeCategory ensures the ranking resets for each group
    # left join and coalesce to ensure we are not dropping customers without repayments
    # case statements to bucket customers based on corrected ages
    qry = """
    WITH RepaymentTotals AS (
        SELECT 
            CustomerID, 
            COUNT(RepaymentID) as TotalRepayments
        FROM repayments
        GROUP BY CustomerID
    ),
    
    CategorizedData AS (
        SELECT 
            cc.CustomerID, 
            cc.Age, 
            cc.CorrectedAge, 
            cc.Gender,
            CASE 
                WHEN cc.CorrectedAge < 20 THEN 'Teen'
                WHEN cc.CorrectedAge >= 20 AND cc.CorrectedAge < 30 THEN 'Young Adult'
                WHEN cc.CorrectedAge >= 30 AND cc.CorrectedAge < 60 THEN 'Adult'
                WHEN cc.CorrectedAge >= 60 THEN 'Pensioner'
            END AS AgeCategory,
            COALESCE(rt.TotalRepayments, 0) AS TotalRepayments
        FROM corrected_customers cc
        LEFT JOIN RepaymentTotals rt ON cc.CustomerID = rt.CustomerID
    )
    
    SELECT 
        CustomerID, 
        Age, 
        CorrectedAge, 
        Gender, 
        AgeCategory,
        DENSE_RANK() OVER (
            PARTITION BY AgeCategory 
            ORDER BY TotalRepayments DESC
        ) AS Rank
    FROM CategorizedData;
    """

    return qry
