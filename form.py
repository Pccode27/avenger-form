from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
import time
import os


driver = webdriver.Chrome()
form_url = f"file:///{os.getcwd()}/form.html"
driver.get(form_url)

time.sleep(60)

driver.find_element(By.ID, "name").send_keys("Prashant Chauhan")
driver.find_element(By.ID, "email").send_keys("prashant@jobsearch.com")

driver.find_element(By.XPATH, '//button[text()="Next"]').click()
time.sleep(50)  


Select(driver.find_element(By.ID, "position")).select_by_visible_text("Selenium-Hulk")

resume_path = os.path.abspath("sample_resume.pdf")  
driver.find_element(By.ID, "resume").send_keys(resume_path)


driver.find_element(By.XPATH, '//button[text()="Submit Application"]').click()


time.sleep(40)
print("✅ Submitted! Page text:")
print(driver.find_element(By.TAG_NAME, "body").text)

driver.quit()
