import requests, json, os, time, re
from bs4 import BeautifulSoup
from urllib.parse import urljoin
from dotenv import load_dotenv

load_dotenv()

def catalog_scraping():
    base_url = os.getenv("BASE_URL")
    

    try:
        response = requests.get(base_url)
        response.raise_for_status() 
    except requests.exceptions.RequestException as e:
        print(f"Error accessing the website: {e}")
        return

    soup = BeautifulSoup(response.text, 'html.parser')
    catalog_links = []
    

    for a_tag in soup.find_all('a'):
        href = a_tag.get('href')
        title = a_tag.get_text(strip=True)
        

        if href and title:
            full_url = urljoin(base_url, href)
            
            if full_url.startswith(base_url) and full_url.endswith('.html'):
                link_data = {"title": title, "url": full_url}
                
                if link_data not in catalog_links:
                    catalog_links.append(link_data)


    with open('catalog.json', 'w', encoding='utf-8') as json_file:
        json.dump(catalog_links, json_file, ensure_ascii=False, indent=4)
        
    print(f"Success! {len(catalog_links)} links were saved in 'catalog.json'.")


def clean_filename(name):
    """Remove invalid characters for folder and file names on Windows/Linux/Mac."""
    return re.sub(r'[\\/*?:"<>|]', "", name).strip()


def texts_processing():
    headers = {
    'User-Agent': os.getenv("HEADERS")
    }   
    base_url = os.getenv("BASE_URL")
    
    # 1. Read the JSON generated in the previous step
    try:
        with open('catalog.json', 'r', encoding='utf-8') as f:
            catalog = json.load(f)
    except FileNotFoundError:
        print("Catalog.json file not found. Run the first script before.")
        return

    # 2. Iterate over each URL in the catalog
    for item in catalog:
        title = item['title']
        url = item['url']
        
        # Create the data/<title> directory
        folder_path = os.path.join("data", title)
        os.makedirs(folder_path, exist_ok=True) # exist_ok=True prevents error if folder already exists
        if os.path.exists(folder_path):
            print(f"  -> The text for {title} has already been downloaded. Skipping.")
            continue
        print(f"\nProcessing: {title}")
        
        try:
            response = requests.get(url, headers=headers, timeout=15)
            response.raise_for_status()
            soup = BeautifulSoup(response.text, 'html.parser')
            
            # 3. Search for the "Text" label (searching for the exact word alone or with spaces)
            label_text = soup.find(string=re.compile(r'^\s*Text\s*$', re.IGNORECASE))
            
            if not label_text:
                print(f"  -> 'Text' label not found on the page. Saving to data_errors.")
                error_folder = os.path.join("data_errors", title)
                os.makedirs(error_folder, exist_ok=True)
                with open(os.path.join(error_folder, "text_label_not_found.txt"), 'w', encoding='utf-8') as f:
                    pass
                continue
                
            # 4. Find the first <a> link that appears in the HTML right after the "Text" label
            first_link = label_text.find_next('a')
            
            if not first_link:
                print("  -> No link found after the label. Saving to data_errors.")
                error_folder = os.path.join("data_errors", title)
                os.makedirs(error_folder, exist_ok=True)
                with open(os.path.join(error_folder, "link_not_found.txt"), 'w', encoding='utf-8') as f:
                    pass
                continue
                
            href_link = first_link.get('href')
            link_title = first_link.get_text(strip=True) or "untitled_text"
            safe_filename = clean_filename(link_title)
            
            text_url = urljoin(url, href_link)
            
            # 5. Check if the link belongs to the earlychristianwritings.com site
            if text_url.startswith(base_url):
                file_path = os.path.join(folder_path, f"{safe_filename}.txt")
                if os.path.exists(file_path):
                    print(f"  -> The text for {title} has already been downloaded. Skipping.")
                    continue
                print(f"  -> Downloading text: '{link_title}'...")
                
                text_response = requests.get(text_url, headers=headers, timeout=15)
                text_response.raise_for_status()
                text_soup = BeautifulSoup(text_response.text, 'html.parser')
                
                # Extract main text. Since older sites don't use semantic tags like <main>,
                # the best approach is to get all paragraphs (<p>) or the plain text from <body>.
                paragraphs = text_soup.find_all('p')
                if paragraphs:
                    main_text = "\n\n".join([p.get_text(strip=True) for p in paragraphs])
                else:
                    # Fallback: if no <p> tags, get all text from the page separated by newlines
                    main_text = text_soup.body.get_text(separator='\n', strip=True) if text_soup.body else ""
                
                # 6. Save text to data/<title>/<link-title>.txt
                with open(file_path, 'w', encoding='utf-8') as text_file:
                    text_file.write(main_text)
                    
                print(f"  -> Saved to: {file_path}")
            else:
                print(f"  -> The first link ({text_url}) is external. Saving to data_external.")
                external_folder = os.path.join("data_external", title)
                os.makedirs(external_folder, exist_ok=True)
                with open(os.path.join(external_folder, f"{safe_filename}.txt"), 'w', encoding='utf-8') as f:
                    pass

                
        except requests.exceptions.Timeout:
            print(f"  -> Timeout error processing {url}: The request took longer than 15 seconds. Skipping...")
        except requests.exceptions.RequestException as e:
            print(f"  -> Connection error processing {url}: {e}")
            error_folder = os.path.join("data_errors", title)
            os.makedirs(error_folder, exist_ok=True)
            with open(os.path.join(error_folder, "request_error.txt"), 'w', encoding='utf-8') as f:
                pass
        except Exception as e:
            print(f"  -> Unexpected error in {url}: {e}")
            error_folder = os.path.join("data_errors", title)
            os.makedirs(error_folder, exist_ok=True)
            with open(os.path.join(error_folder, "unexpected_error.txt"), 'w', encoding='utf-8') as f:
                pass
            
        # Pause to avoid overloading the site server (good scraping practice)
        time.sleep(6)

if __name__ == "__main__":
    catalog_scraping()
    texts_processing()


