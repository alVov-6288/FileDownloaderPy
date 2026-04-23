import threading
import requests
import os


def download_file(url, folder="downloads"):
    try:
        # Create the directory if it doesn't exist
        if not os.path.exists(folder):
            os.makedirs(folder)
            
        # Extract filename from the URL
        local_filename = os.path.join(folder, url.split("/")[-1])
        
        print(f"Starting download: {url}")
        
        # Use stream=True to handle large files efficiently
        with requests.get(url, stream=True) as r:
            r.raise_for_status()
            with open(local_filename, 'wb') as f:
                for chunk in r.iter_content(chunk_size=8192):
                    f.write(chunk)
                    
        print(f"Finished: {local_filename}")
    except Exception as e:
        print(f"Error downloading {url}: {e}")

# List of URLs to download
urls = [
    "https://media.tenor.com/WUlNxg7FeAAAAAAj/korean-reaction-image-tomatoes.gif",
    "https://media1.tenor.com/m/vwS07s_ASSAAAAAd/korean-reaction-pictures-silly.gif",
    "https://media1.tenor.com/m/be0frzkeqSAAAAAd/angel-korean-reaction-pic-korean-reaction-pic.gif"
]

def main():
    threads = []

    # 1. Create and start a thread for each URL
    for url in urls:
        thread = threading.Thread(target=download_file, args=(url,))
        thread.start()
        threads.append(thread)

    # 2. Join threads to wait for all downloads to finish before exiting
    for thread in threads:
        thread.join()

    print("\nAll downloads completed.")

if __name__ == "__main__":
    main()
