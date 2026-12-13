import pyautogui
import time
from datetime import datetime

pyautogui.FAILSAFE = True  # Enable fail-safe feature
pyautogui.PAUSE = 0.5  # Set a pause duration between actions

print("Step1: Open a Microsoft Edge browser and navigate to the desired website.")
pyautogui.press('win')  # Open the Start menu
time.sleep(1)  # Wait for the Start menu to open
pyautogui.write('Microsoft Edge', interval=0.2)  # Type the browser name
time.sleep(1)  # Wait for the search results to appear
pyautogui.press('enter')  # Press Enter to open the browser
time.sleep(2)  # Wait for the browser to open

print("Step2: Open a new tab and navigate to the StockExchange website.")
pyautogui.hotkey('ctrl', 't')  # Open a new tab
time.sleep(1)  # Wait for the new tab to open 
pyautogui.write('https://www.nseindia.in/', interval=0.2)  # Type the website URL
time.sleep(1)  # Wait for the URL to be typed
pyautogui.press('enter')  # Press Enter to navigate to the website
time.sleep(3)  # Wait for the website to load

print("Step3: Extract the desired stock information.")
print("Nifty50 - 159,729")
print("Nifty50 percentage - 165, 720")
print("Open - 368,756")
print("High - 615, 754")
print("Low - 838, 755")
pyautogui.moveTo(170, 725)  # Move the mouse to a specific position on the page
pyautogui.doubleClick()  # Click on the desired element
pyautogui.hotkey('ctrl', 'c')  # Copy the extracted stock information to the clipboard
pyautogui.hotkey('ctrl', 't')  # Open a new tab

print("Step4: Open Google Sheets and paste the copied stock information.")
pyautogui.write('https://docs.google.com/spreadsheets/u/0/', interval=0.2)  # Type the website URL
time.sleep(1)  # Wait for the URL to be typed
pyautogui.press('enter')  # Press Enter to navigate to the website
time.sleep(3)  # Wait for the website to load

print("Step5: Create a new Google Sheets document and paste the copied stock information.")
pyautogui.moveTo(338, 334)  # Move the mouse to a specific position on the page
pyautogui.click()  # Click on the "Blank" option to create a new Google Sheets document
time.sleep(3)  # Wait for the new document to open

print("Step6: Create headers for the stock information columns and paste the copied stock information.")
pyautogui.write('Date & Time',interval=0.2)  # Type the header for the date and time column
pyautogui.press('tab')  # Press Tab to move to the next column
pyautogui.write('Nifty50',interval=0.2)  # Type the header for the Nifty50 column
pyautogui.press('tab')  # Press Tab to move to the next column
pyautogui.write('Nifty50 percentage',interval=0.2)  #
pyautogui.press('tab')  # Press Tab to move to the next column
pyautogui.write('Open',interval=0.2)  # Type the header for the Open column
pyautogui.press('tab')  # Press Tab to move to the next column
pyautogui.write('High',interval=0.2)  # Type the header for the High column
pyautogui.press('tab')  # Press Tab to move to the next column
pyautogui.write('Low',interval=0.2)  # Type the header for the Low column
pyautogui.press('tab')  # Press Tab to move to the next column
pyautogui.write('Comments',interval=0.2)  # Type the header for the Comments column
pyautogui.press('enter')  # Press Enter to move to the next row

print("Step7: Goto the second row first cell.")
pyautogui.press('left',interval=0.2)  # Press Left to move to the first cell of the second row
pyautogui.press('left',interval=0.2) # Press Left to move to the first cell of the second row
pyautogui.press('left',interval=0.2) # Press Left to move to the first cell of the second row
pyautogui.press('left',interval=0.2) # Press Left to move to the first cell of the second row
pyautogui.press('left',interval=0.2) # Press Left to move to the first cell of the second row
pyautogui.press('left',interval=0.2) # Press Left to move to the first cell of the second row
pyautogui.write(datetime.now().strftime("%Y-%m-%d"),interval=0.2)  # Type the current date and time
pyautogui.press('tab')  # Press Tab to move to the next cell
pyautogui.hotkey('ctrl', 'v')  # Paste the copied stock information into the Goog   le Sheets document
pyautogui.press('tab')  # Press Tab to move to the next cell

print("Step8: Move the website and get the data and paste in the Google Sheets document.")
pyautogui.hotkey('ctrl', 'shift', 'tab')  # Press Ctrl+Shift+Tab to switch to the previous tab (StockExchange website)
pyautogui.moveTo(185, 764)  # Move the mouse to a specific position on the page
pyautogui.tripleClick()  # Click on the desired element
pyautogui.hotkey('ctrl', 'c')  # Copy the extracted stock information to the clipboard
pyautogui.hotkey('ctrl', 'tab')  # Press Ctrl+Tab to switch to the previous tab (Google Sheets document)
pyautogui.hotkey('ctrl', 'v')  # Paste the copied stock information into the Google Sheets document
pyautogui.press('right')  # Press Right to move to the next cell

pyautogui.hotkey('ctrl', 'shift', 'tab')  # Press Ctrl+Shift+Tab to switch to the previous tab (StockExchange website)
pyautogui.moveTo(389, 755)  # Move the mouse to a   specific position on the page
pyautogui.doubleClick()  # Click on the desired element
pyautogui.hotkey('ctrl', 'c')  # Copy the extracted stock information
pyautogui.hotkey('ctrl','tab')  # Hold down the Ctrl key
pyautogui.hotkey('ctrl','v') # Paste the copied stock information into the Google Sheets document
pyautogui.press('tab')  # Press Tab to move to the next cell

pyautogui.hotkey('ctrl', 'shift', 'tab')  # Press Ctrl+Shift+Tab to switch to the previous tab (StockExchange website)
pyautogui.moveTo(598, 763)  # Move the mouse to a   specific position on the page
pyautogui.doubleClick()  # Click on the desired element
pyautogui.hotkey('ctrl', 'c')  # Copy the extracted stock information
pyautogui.hotkey('ctrl','tab')  # Hold down the Ctrl key
pyautogui.hotkey('ctrl','v') # Paste the copied stock information into the Google Sheets document
pyautogui.press('tab')  # Press Tab to move to the next cell

pyautogui.hotkey('ctrl', 'shift', 'tab')  # Press Ctrl+Shift+Tab to switch to the previous tab (StockExchange website)
pyautogui.moveTo(804, 759)  # Move the mouse to a   specific position on the page
pyautogui.doubleClick()  # Click on the desired element
pyautogui.hotkey('ctrl', 'c')  # Copy the extracted stock information
pyautogui.hotkey('ctrl','tab')  # Hold down the Ctrl key
pyautogui.hotkey('ctrl','v') # Paste the copied stock information into the Google Sheets document
pyautogui.press('tab')  # Press Tab to move to the next cell

pyautogui.write('Todays Stock Report',interval=0.2)  # Type the header for the row
pyautogui.press('enter')  # Press Enter to move to the next row
pyautogui.hotkey('alt', 'F')  # Press Alt+F to open the File menu
#go to file rename and save as 
pyautogui.press('Down',9,interval=0.1)  # Press Down to navigate to the "Rename" option
pyautogui.press('enter')  # Press Enter to select the "Rename" option
time.sleep(1)  # Wait for the Rename dialog to open
# save file name as daily_report_2025-06-17.xlsx
pyautogui.write(f'Daily_Stock_Report_{datetime.now().strftime("%Y-%m-%d")}', interval=0.2)  # Type the new filename with a timestamp
pyautogui.press('enter')  # Press Enter to save the file with the new

#take screenshot of the report and save it as Daily_Stock_Report_2026-12-11.png 
pyautogui.screenshot(f'Daily_Stock_Report_{datetime.now().strftime("%Y-%m-%d")}.png')  # Take a screenshot of the report and save it with a timestamped filename
time.sleep(1)  # Wait for the screenshot tool to open
