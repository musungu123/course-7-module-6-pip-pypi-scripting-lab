from datetime import datetime
import requests

def generate_log(data):
    if not isinstance(data, list):
        raise ValueError("Data must be a list")
    return write_log(data)

def fetch_data(url="https://jsonplaceholder.typicode.com/posts/1"):
    """Fetch a post from a public API and return it as a dict."""
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        return response.json()
    except requests.RequestException as e:
        print(f"API request failed: {e}")
        return {}


def write_log(entries):
    """Write a list of log strings to a date-stamped text file."""
    filename = f"log_{datetime.now().strftime('%Y%m%d')}.txt"
    try:
        with open(filename, "w", encoding="utf-8") as file:
            for entry in entries:
                file.write(f"{entry}\n")
        print(f"Log written to {filename}")
        return filename
    except OSError as e:
        print(f"Failed to write log file: {e}")
        return None


if __name__ == "__main__":
    post = fetch_data()
    title = post.get("title", "No title found")
    print("Fetched Post Title:", title)

    log_data = [
        "User logged in",
        "User updated profile",
        f"Fetched API post: {title}",
        "Report exported",
    ]
    write_log(log_data)


