from db import get_connection

class DBOperations:
    def save_job(job):

        conn = get_connection()

        cur = conn.cursor()

        cur.execute(
            """
            INSERT INTO jobs
            (
                job_id,
                title,
                company,
                location,
                description,
                url
            )
            VALUES (%s,%s,%s,%s,%s,%s)

            ON CONFLICT(job_id)
            DO NOTHING
            """,
            (
                str(job["id"]),
                job["title"],
                job["company"]["display_name"],
                job["location"]["display_name"],
                job["description"],
                job["redirect_url"]
            )
        )

        conn.commit()

        cur.close()
        conn.close()

    def get_jobs():

        conn = get_connection()

        cur = conn.cursor()

        cur.execute("""
            SELECT
                id,
                title,
                description
            FROM jobs
        """)

        rows = cur.fetchall()

        cur.close()
        conn.close()

        return rows
    
    def save_jobs(jobs):
        for items in jobs:
            job = Job(
                title=item["title"],
                company=item["company"],
                description=item["description"],
                url=item["url"]
             )
            save_job(job)
    
    def update_score(jobs):
        conn = get_connection()

        cur = conn.cursor()

        cur.execute(
            """
            UPDATE jobs
            SET score = %s
            WHERE id = %s
            """,
            (
                str(job["id"]),
                job["score"],
            )
        )

        conn.commit()

        cur.close()
        conn.close()
    
    def update_jobs_score(jobs):

        for items in jobs:
            job = Job(
                id=item["id"],
                score=item["score"],
             )
            update_score(job)
    
    def get_top_scored_jobs():
        conn = get_connection()

        cur = conn.cursor()

        cur.execute(
            """
            SELECT * FROM jobs order by score desc limit 10
            """)

        rows = cur.fetchall()

        cur.close()
        conn.close()

        return rows
      



