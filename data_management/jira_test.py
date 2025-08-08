import sqlite3
import pprint

def lookup_helper(
    issue_key: str = None,
    project_key: str = None,
    project_name: str = None,
    assignee: str = None
) -> list[dict]:
    """
    Query the specified table in schedule.db, filter optionally,
    and return aggregated Comment/LogWork fields with optional metadata.

    Args:
        table (str): Table to query.
        issue_key, project_key, project_name, assignee (str, optional): Filter values.

    Returns:
        list[dict]: List of row dicts with aggregated fields.
    """
    conn = sqlite3.connect("schedule.db")
    cursor = conn.cursor()

    # Build dynamic WHERE clause
    query = f"SELECT * FROM jira"
    conditions = []
    params = []

    if issue_key:
        conditions.append("Issue_key = ?")
        params.append(issue_key)
    if project_key:
        conditions.append("Project_key = ?")
        params.append(project_key)
    if project_name:
        conditions.append("Project_name = ?")
        params.append(project_name)
    if assignee:
        conditions.append("Assignee = ?")
        params.append(assignee)

    if conditions:
        query += " WHERE " + " AND ".join(conditions)

    cursor.execute(query, params)
    rows = cursor.fetchall()
    column_names = [desc[0] for desc in cursor.description]

    # Index map for fast lookup
    idx_map = {col: i for i, col in enumerate(column_names)}

    # Dynamically extract comment and logwork fields
    comment_cols = [i for i, col in enumerate(column_names) if col.startswith("Comment")]
    logwork_cols = [i for i, col in enumerate(column_names) if col.startswith("LogWork")]

    output = []
    for row in rows:
        comments = "\n".join(
            f"{column_names[i]}: {row[i]}"
            for i in comment_cols if row[i] not in (None, "", " ")
        )

        logworks = "\n".join(
            f"{column_names[i]}: {row[i]}"
            for i in logwork_cols if row[i] not in (None, "", " ")
        )

        output.append({
            "Issue_key": row[idx_map["Issue_key"]] if "Issue_key" in idx_map else None,
            "Project_key": row[idx_map["Project_key"]] if "Project_key" in idx_map else None,
            "Project_name": row[idx_map["Project_name"]] if "Project_name" in idx_map else None,
            "Assignee": row[idx_map["Assignee"]] if "Assignee" in idx_map else None,
            "Summary": row[idx_map["Summary"]] if "Summary" in idx_map else None,
            "Comments": comments,
            "LogWork": logworks
        })

    conn.close()
    return output

if __name__ == "__main__":
    pprint.pprint(lookup_helper(
        project_key='AIH',
        assignee='Evan LIOE'))