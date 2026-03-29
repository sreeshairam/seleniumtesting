from selenium import webdriver
from selenium.webdriver.common.by import By
import time

# Open browser
driver = webdriver.Chrome()

# Open Home Page
driver.get("file:///C:/Users/user/Desktop/portfolio/index.html")

# Check title
assert "Portfolio" in driver.title

# Navigate to About page
driver.find_element(By.LINK_TEXT, "About").click()
time.sleep(1)

# Verify About page
assert "About Me" in driver.page_source

# Navigate to Projects page
driver.find_element(By.LINK_TEXT, "Projects").click()
time.sleep(1)

# Verify Projects list
projects = driver.find_elements(By.TAG_NAME, "li")
assert len(projects) > 0

# Navigate to Contact page
driver.find_element(By.LINK_TEXT, "Contact").click()
time.sleep(1)

# Fill form
driver.find_element(By.ID, "name").send_keys("Test User")
driver.find_element(By.ID, "email").send_keys("test@email.com")

# Submit form
driver.find_element(By.TAG_NAME, "button").click()
assert driver.title == "My Portfolio"
assert driver.find_element(By.ID, "email").is_displayed()

print("All tests passed!")

