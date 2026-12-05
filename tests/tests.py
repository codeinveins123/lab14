from django.contrib.staticfiles.testing import StaticLiveServerTestCase
from django.urls import reverse
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from main.models import Category, Product

class UserJourneyTest(StaticLiveServerTestCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        options = webdriver.ChromeOptions()
        options.add_argument("--headless=new")
        options.add_argument("--window-size=1920,1080")
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")
        try:
            cls.browser = webdriver.Chrome(options=options)
        except Exception:
            super().tearDownClass()
            raise
        cls.wait = WebDriverWait(cls.browser, 10)

    @classmethod
    def tearDownClass(cls):
        cls.browser.quit()
        super().tearDownClass()

    def setUp(self):
        category = Category.objects.create(name="Электроника", slug="electronics")
        Product.objects.create(name="Смартфон", slug="smartfon", price=50000, category=category)
        Product.objects.create(name="Чайник", slug="chainik", price=2000, category=category)

    def test_catalog_search(self):
        self.browser.get(self.live_server_url + reverse("product_list"))
        search_box = self.wait.until(
            lambda d: next((e for e in d.find_elements(By.NAME, "search") if e.is_displayed()), None)
        )
        search_box.send_keys("Смартфон", Keys.ENTER)

        self.wait.until(EC.url_contains("search="))
        body = self.browser.find_element(By.TAG_NAME, "body")
        self.wait.until(EC.text_to_be_present_in_element((By.TAG_NAME, "body"), "Смартфон"))
        self.assertNotIn("Чайник", body.text)