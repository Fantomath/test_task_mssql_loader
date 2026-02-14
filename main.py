import pandas as pd
import pyodbc
from queries import QUERY_TASK_2, QUERY_TASK_4, QUERY_TASK_5



def get_connection():
    return pyodbc.connect(
        "DRIVER={ODBC Driver 18 for SQL Server};"
        "SERVER=localhost,1433;"
        "DATABASE=test_task_db;"
        "UID=sa;"
        "PWD=StrongPass123!;"
        "Encrypt=no;"
        "TrustServerCertificate=yes;"
    )


def load_excel_to_db():
    excel_file = "Test_study.xlsx"

    df = pd.read_excel(excel_file)

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("DELETE FROM Test_study;")
    conn.commit()

    df["defaultDateLoan"] = pd.to_datetime(
        df["defaultDateLoan"], errors="coerce"
    ).dt.date

    df["defaultDatePercent"] = pd.to_datetime(
        df["defaultDatePercent"], errors="coerce"
    ).dt.date

    df = df.where(pd.notnull(df), None)

    sql = """
    INSERT INTO Test_study (
        accountNumber,
        CreditAmount,
        loanDebtBalance,
        pastDueLoan,
        pastDuePercent,
        dpdLoan,
        dpdPercent,
        defaultDateLoan,
        defaultDatePercent,
        clientId,
        office
    )
    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """

    for row in df.itertuples(index=False):
        cursor.execute(sql, *row)

    conn.commit()
    conn.close()

    print(f"OK: inserted {len(df)} rows into test_task_db.dbo.Test_study")


def run_task_2():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(QUERY_TASK_2)
    rows = cursor.fetchall()
    columns = [col[0] for col in cursor.description]

    print("\n" + "=" * 80)
    print("TASK 2 RESULT")
    print("=" * 80)

    print(columns)
    for row in rows:
        print(tuple(row))

    conn.close()

def run_task_4():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(QUERY_TASK_4)
    rows = cursor.fetchall()
    columns = [col[0] for col in cursor.description]

    print("\n" + "=" * 80)
    print("TASK 4 RESULT")
    print("=" * 80)

    print(columns)
    for row in rows:
        print(tuple(row))

    conn.close()

def run_task_5():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(QUERY_TASK_5)
    rows = cursor.fetchall()
    columns = [col[0] for col in cursor.description]

    print("\n" + "=" * 80)
    print("TASK 5 RESULT")
    print("=" * 80)

    print(columns)
    for row in rows:
        print(tuple(row))

    conn.close()


if __name__ == "__main__":
    load_excel_to_db()
    run_task_2()
    run_task_4()
    run_task_5()