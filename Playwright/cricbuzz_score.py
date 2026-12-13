from playwright.sync_api import sync_playwright 
from datetime import datetime

# Daily Cricket Report Bot
# Open chromium browser
with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)  # Launch the Chromium browser in non-headless mode
    page = browser.new_page()  # Create a new page in the browser
    page.goto("https://www.cricbuzz.com/")  # Navigate to the Cricbuzz website

    # Wait for the page to load completely
    page.wait_for_load_state("domcontentloaded")
    #Set timeout to 60 seconds
    page.set_default_timeout(60000)
    page.wait_for_selector(r"div.wb\:h-\[164px\].my-2")  # Wait for the element to be available
    match_data = page.locator(r"div.wb\:h-\[164px\].my-2")  # Get the text content of the desired element
    match_details = match_data.locator(r"a").first.inner_text()  # Get the text content of the desired element
    
    # If no live match is found, display no live matches found
    if not match_details:
        print("No live matches found.")
    else:
        print(f"Match Details: {match_details}")
        #Take a screenshot of the Cricbuzz homepage
        page.screenshot(path=f"score.png")
        #format and save the match details in a text file
        match_details_path = f"Daily_Cricket_Match_Details_{datetime.now().strftime('%Y-%m-%d')}.txt"
        match_details_file = open(match_details_path, "w")
        match_details_file.write(match_details)
        match_details_file.close()
    
    