import requests

URL = "https://remoteok.com/api"

def fetch_jobs():

    response = requests.get(
        URL,
        headers={
            "User-Agent": "Mozilla/5.0"
        }
    )

    data = response.json()

    jobs = []

    for item in data[1:]:

        job = {
            "title": item.get("position"),
            "company": item.get("company"),
            "description": item.get("description"),
            "url": item.get("url")
        }

        jobs.append(job)

    return jobs

if __name__ == "__main__":
    
    jobs = fetch_jobs()

    print(jobs[:2])