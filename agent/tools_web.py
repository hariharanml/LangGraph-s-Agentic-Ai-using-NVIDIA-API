from langchain.tools import tool
from selenium import webdriver

@tool
def open_job_page(url: str):
    """Open job application page"""
    driver = webdriver.Chrome()
    driver.get(url)
    return "Job page opened for user review."
