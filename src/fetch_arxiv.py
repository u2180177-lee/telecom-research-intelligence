import arxiv
from pathlib import Path
import time

SAVE_DIR = Path("data/pdfs")
SAVE_DIR.mkdir(parents=True, exist_ok=True)

# Keywords tailored to your telecommunications background
QUERY = "wireless communication 5G"

def download_papers():
    print(f"🔍 Searching arXiv for papers about '{QUERY}'...")
    
    client = arxiv.Client()
    search = arxiv.Search(
        query=QUERY,
        max_results=30,
        sort_by=arxiv.SortCriterion.SubmittedDate
    )

    # Force retrieval of the result list to avoid loop skipping due to network delays
    results = list(client.results(search))
    
    if not results:
        print("⚠️ No papers found. Please check your network or try different keywords.")
        return

    print(f"✅ Found {len(results)} papers. Starting download...")

    for result in results:
        # Remove illegal filename characters to avoid Windows save errors
        clean_title = "".join([c for c in result.title if c.isalnum() or c in (' ', '_')]).strip()
        file_name = f"{clean_title[:50]}.pdf"
        
        print(f"Downloading: {result.title}")
        try:
            # Use the official built-in download method to ensure a real PDF is retrieved
            result.download_pdf(dirpath=str(SAVE_DIR), filename=file_name)
            print(f"   🍺 Successfully saved: {file_name}")
            # Polite pause to avoid getting IP-blocked
            time.sleep(2) 
        except Exception as e:
            print(f"   ❌ Download error: {e}")

if __name__ == "__main__":
    download_papers()
    print("\n✨ Download task finished! Please check the data/pdfs folder.")