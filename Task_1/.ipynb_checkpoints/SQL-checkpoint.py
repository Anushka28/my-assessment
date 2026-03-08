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
Each question in this section is isolated, for example, you do not need to consider how Q5 may affect Q4.
Remember to clean your data.

"""


def question_1():
    """
    Find the name, surname and customer ids for all the duplicated customer ids in the customers dataset.
    Return the `Name`, `Surname` and `CustomerID`
    """
    # First search for duplicate CustomerID's, then fetch the Names and Surnames attached to the duplicate CustomerIDs
    qry = """
    SELECT 
        Name, 
        Surname, 
        CustomerID
    FROM 
        customers
    WHERE
        CustomerID IN (
            SELECT CustomerID
            FROM customers
            GROUP BY CustomerID
            HAVING COUNT(*) > 1
        );
    """

    return qry


def question_2():
    """
    Return the `Name`, `Surname` and `Income` of all female customers in the dataset in descending order of income
    """

    #Mark duplicates with row numbers, remove duplicate rows (retain 1 row only), then return Name, Surname and Income of Female customers by descending Income
    qry = """
    WITH CTE AS (
    SELECT 
        CustomerID, 
        ROW_NUMBER() OVER (
            PARTITION BY CustomerID 
            ORDER BY (SELECT NULL)
        ) AS RowNum
    FROM customers
    )
    DELETE FROM customers
    WHERE CustomerID IN (
        SELECT CustomerID 
        FROM CTE 
        WHERE RowNum > 1
    );
    
    SELECT
        Name, 
        Surname, 
        Income
    FROM 
        customers
    WHERE 
        Gender = 'Female'
    ORDER BY 
        Income DESC;
    """

    return qry


def question_3():
    """
    Calculate the percentage of approved loans by LoanTerm, with the result displayed as a percentage out of 100.
    ie 50 not 0.5
    There is only 1 loan per customer ID.
    """

    # Only count rows where ApprovalStatus is 'Approved' - then convert to percentage (out of 100); Group the calculation by loan term so that you see the approval rating by each loan term. 
    qry = """
    SELECT 
        LoanTerm,
        (COUNT(CASE WHEN ApprovalStatus = 'Approved' THEN 1 END) * 100.0 / COUNT(*)) AS ApprovalPercentage
    FROM 
        loans
    GROUP BY 
        LoanTerm;
    """

    return qry


def question_4():
    """
    Return a breakdown of the number of customers per CustomerClass in the credit data
    Return columns `CustomerClass` and `Count`
    """

    # For each category in CustomerClass, count individual records in each class 
    qry = """
    SELECT 
        CustomerClass, 
        COUNT(CustomerID) AS Count
    FROM 
        credit
    GROUP BY 
        CustomerClass;
    
    """

    return qry


def question_5():
    """
    Make use of the UPDATE function to amend/fix the following: Customers with a CreditScore between and including 600 to 650 must be classified as CustomerClass C.
    """

    qry = """
    UPDATE credit
    SET CustomerClass = 'C'
    WHERE CreditScore BETWEEN 600 AND 650;
    """

    return qry
