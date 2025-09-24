# python 3.11(2) run google chrome at 100% zoom settings, search places on google before running this, login to google account too, disable side bar in hamburger menu, login to whatsapp
import time
import pyautogui
import pyperclip
from PIL import ImageGrab, Image
from pytesseract import pytesseract
import re
from selenium.webdriver.common.by import By
import undetected_chromedriver as uc

city_list = ["Kolkata", "Mumbai", "Nasik", "Ranchi", "Jamshedpur","Patna", "Bangalore", "Hyderabad", "Pune", "Nagpur", "Kanpur", "Bhubaneshwar", "Bhopal", "Varanasi", "Jaipur", "Udaipur"]
# city_list = ["Lucknow", "Delhi", "Noida", "Gurugram", "Chandigarh", "Kolkata", "Mumbai", "Nasik", "Ranchi", "Jamshedpur","Patna", "Bangalore"]
# "Patna", "Bangalore" to run ffot restaurant
biznameclass = "lMbq3e"
time.sleep(5)
mouse_position_top = 275
mouse_position_left = 10
name_ss_pos = (640, 493, 1125, 575) #left top right bottom
biz_details_list = []
biz_details_list_doubtful = []
bizcitylist = []
biznumber_list = []
bizname_list = []
options = uc.ChromeOptions()
options.add_argument('--disable-popup-blocking')
driver = uc.Chrome(options=options)
time.sleep(1)
google_url = "https://www.google.com/maps/place/BangaloreTiffin+-+North+Indian+Vegetarian+Meals/@12.9715895,77.3825478,11z/data=!4m13!1m5!2m4!1sbest+restaurants+bangalore!5m1!4e3!6e5!3m6!1s0x3bae0d5bb5d5decd:0xa343be650d5ba61d!8m2!3d12.9803141!4d77.7478329!15sChpiZXN0IHJlc3RhdXJhbnRzIGJhbmdhbG9yZSIDqAEBWhwiGmJlc3QgcmVzdGF1cmFudHMgYmFuZ2Fsb3JlkgEXbm9ydGhfaW5kaWFuX3Jlc3RhdXJhbnSaASNDaFpEU1VoTk1HOW5TMFZKUTBGblNVUjVjVXhoVUdaM0VBReABAA!16s%2Fg%2F11gwfzsjns?entry=ttu"
driver.get(google_url)
driver.execute_script("window.open('https://web.whatsapp.com/','_blank')")
time.sleep(30)
driver.switch_to.window(driver.window_handles[0])
time.sleep(35)

for city in city_list:
    google_url = "https://www.google.com/maps/search/event+planners+in+" + city.lower()
    driver.get(google_url)
    time.sleep(12)
    mouse_position_top = 275
    mouse_position_left = 10
    try:
        location = pyautogui.locateOnScreen('C:/Users/dr275/automation_files/justdial/result_text.png', confidence=0.85)
        mouse_position_left = location.left - 10
        mouse_position_top = location.top + 95
    except:
        print("bn ")
    while True:
        try:
            time.sleep(2)
            pyautogui.moveTo(mouse_position_left, mouse_position_top)
            time.sleep(1)
            time.sleep(1)
            pyautogui.click()
            time.sleep(1)

            # screenshot = ImageGrab.grab(bbox=name_ss_pos)
            # name_image_path = "C:/Users/dr275/automation_files/justdial/temps/temp_no.png"
            # screenshot.save(name_image_path)
            # screenshot.close()
            # path_to_tesseract = "C:/Program Files/Tesseract-OCR/tesseract.exe"
            # img = Image.open(name_image_path)
            # pytesseract.tesseract_cmd = path_to_tesseract
            # https://www.google.com/maps/place/BangaloreTiffin+-+North+Indian+Vegetarian+Meals/@12.9715895,77.3825478,11z/data=!4m13!1m5!2m4!1sbest+restaurants+bangalore!5m1!4e3!6e5!3m6!1s0x3bae0d5bb5d5decd:0xa343be650d5ba61d!8m2!3d12.9803141!4d77.7478329!15sChpiZXN0IHJlc3RhdXJhbnRzIGJhbmdhbG9yZSIDqAEBWhwiGmJlc3QgcmVzdGF1cmFudHMgYmFuZ2Fsb3JlkgEXbm9ydGhfaW5kaWFuX3Jlc3RhdXJhbnSaASNDaFpEU1VoTk1HOW5TMFZKUTBGblNVUjVjVXhoVUdaM0VBReABAA!16s%2Fg%2F11gwfzsjns?entry=ttu
            # business_name = pytesseract.image_to_string(img)
            # try:
            time.sleep(1)
            namez = driver.find_element(By.XPATH, '//*[contains(@class, "'+biznameclass+'")]/div[1]/h1')
            # namez = namez.fi
            print(namez)
            business_name = namez.text
            time.sleep(1)
            # except:
            #     print("no name found")

            pyautogui.moveTo(660, 510)
            pyautogui.scroll(-300)

            time.sleep(2)
            business_address = ""
            business_number = ""
            try:
                location = pyautogui.locateOnScreen('C:/Users/dr275/automation_files/justdial/location.png', confidence=0.85)
                copy_location_x = location.left + location.width / 2
                copy_location_y = location.top + location.height / 2
                pyautogui.moveTo(copy_location_x + 110, copy_location_y)
                pyautogui.click()
                time.sleep(0.2)
                business_address = pyperclip.paste()
            except:
                print("not having location icon")
            time.sleep(2)
            pyautogui.scroll(-400)
            time.sleep(1)

            try:
                location = pyautogui.locateOnScreen('C:/Users/dr275/automation_files/justdial/phone.png', confidence=0.9)
                copy_location_x = location.left + location.width / 2
                copy_location_y = location.top + location.height / 2
                pyautogui.moveTo(copy_location_x + 110, copy_location_y)
                pyautogui.click()
                time.sleep(0.2)
                business_number = pyperclip.paste()
            except:
                print("not having number icon")

            city_text = ""
            if business_address.strip() != "":
                address_text_r = business_address[::-1]
                pattern = r"\d{6}.*,.*,.*,"
                city_text = re.findall(pattern, address_text_r)[0]

                print(city_text)
                if city_text.count(',') > 2:
                    city_text = city_text.split(',')[1] + ',' + city_text.split(',')[2]
                if city_text.strip() != "":
                    city_text = city_text[::-1].strip()

            time.sleep(2)
            to_add = True
            if len(business_number) > 14:
                to_add = False
            if len(business_number)>10:
                if business_number[0] == '0':
                    business_number = "+91" + business_number[1::]

            if len(business_number) == 10:
                business_number = "+91" + business_number

            has_whatsapp = True
            try:
                driver.switch_to.window(driver.window_handles[1])
                time.sleep(1)
                whatsapp_url = "https://web.whatsapp.com/send/?phone=" + business_number.replace('+','') + "&amp;text&amp;type=phone_number&amp;app_absent=0"
                driver.get(whatsapp_url)
                time.sleep(9)
                try:
                    driver.find_element(By.XPATH, "//*[contains(text(), 'Phone number shared via url is invalid.')]")
                    has_whatsapp = False
                    print("zzzzzzzzzzzzzzzzzzzzzzzzzzz no whatsapp")
                except:
                    print("zzzzzzzzzzzzzzzzzzzzzzz has whatsapp")
            except:
                print("whatsapp link not working")
            driver.switch_to.window(driver.window_handles[0])

            time.sleep(2)
            # try:
            #     location = pyautogui.locateOnScreen('C:/Users/dr275/automation_files/justdial/go_back.png', confidence=0.85)
            #     go_back_x = location.left + location.width / 2
            #     go_back_y = location.top + location.height / 2
            #     pyautogui.moveTo(go_back_x, go_back_y)
            #     pyautogui.click()
            # except:
            #     print("not having back icon in chrome")

            if not has_whatsapp:
                to_add = False

            is_doubtful = False
            business_name = business_name.replace('and','&').replace('AND','&').replace('And','&')
            business_address = business_address.replace('and', '&').replace('AND', '&').replace('And', '&')
            if ' |' in business_name:
                business_name = business_name.split(' |')[0].strip()
            if '(' in business_name:
                business_name = business_name.split('(')[0].strip()

            temp_json = {"business_name": business_name, "business_number": business_number, "city_text": city_text, "full_address": business_address, "to_publish": True}

            if (business_name not in bizname_list) or (business_number not in biznumber_list) or (city_text not in bizcitylist):
                if not (business_name.strip() == "" or business_number.strip() == "" or city_text.strip() == ""):
                    if (':' in business_name) or ('@' in business_name) or ('-' in business_name) :
                        is_doubtful = True
                    if (len(business_name) + len(city_text)) > 50:
                        is_doubtful = True
                    if ('near' in city_text.lower()) or ('opp' in city_text.lower()) or ('raha' in city_text.lower()):
                        is_doubtful = True
                    if to_add:
                        if is_doubtful:
                            biz_details_list_doubtful.append(temp_json)
                        else:
                            biz_details_list.append(temp_json)
                    bizname_list.append(business_name)
                    biznumber_list.append(business_number)
                    bizcitylist.append(city_text)

            f = open("C:/Users/dr275/automation_files/justdial/biz_details.txt", "a", encoding='utf8')
            f.write(str(biz_details_list))
            f.close()
            f = open("C:/Users/dr275/automation_files/justdial/biz_details_doubtful.txt", "a", encoding='utf8')
            f.write(str(biz_details_list_doubtful))
            f.close()

            try:
                driver.find_element(By.XPATH, '//*[contains(text(), "' + "You've reached the end of the list." + '")]')
                break
            except:
                print("not at end")
            # try:
            #     location = pyautogui.locateOnScreen('C:/Users/dr275/automation_files/justdial/end_of_list.png', confidence=0.85)
            #     break
            # except:
            #     print("not at end")

            pyautogui.moveTo(mouse_position_left, mouse_position_top)
            pyautogui.scroll(-220)
            time.sleep(2)
        except Exception as e:
            print("sds error " + str(e))
    f = open("C:/Users/dr275/automation_files/justdial/search_items_done.txt", "a", encoding='utf8')
    f.write(google_url + "\n")
    f.close()