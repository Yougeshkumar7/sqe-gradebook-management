from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class StudentPage:

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def open(self, url):
        self.driver.get(url)

    def add_student(self, name, roll_no):
        name_input = self.wait.until(
            EC.element_to_be_clickable((By.ID, "name-input"))
        )

        name_input.clear()
        name_input.send_keys(name)

        roll_input = self.driver.find_element(By.ID, "roll-input")
        roll_input.clear()
        roll_input.send_keys(str(roll_no))

        self.driver.find_element(By.ID, "add-btn").click()

    def student_row_text(self, roll_no):
        row = self.wait.until(
            EC.visibility_of_element_located(
                (By.ID, f"row-{roll_no}")
            )
        )
        return row.text

    def get_average_display(self, roll_no):
        average = self.wait.until(
            EC.visibility_of_element_located(
                (By.ID, f"average-{roll_no}")
            )
        )
        return average.text

    def add_score(self, roll_no, score):
        row = self.driver.find_element(By.ID, f"row-{roll_no}")

        score_input = self.wait.until(
            EC.element_to_be_clickable(
                (By.ID, f"score-input-{roll_no}")
            )
        )

        score_input.clear()
        score_input.send_keys(str(score))

        self.driver.find_element(
            By.ID, f"score-btn-{roll_no}"
        ).click()

        return row

    def wait_for_average(self, roll_no, expected):
        self.wait.until(
            EC.text_to_be_present_in_element(
                (By.ID, f"average-{roll_no}"),
                f"{expected:.2f}"
            )
        )
        return self.get_average_display(roll_no)

    def wait_for_row_refresh(self, old_row):
        self.wait.until(EC.staleness_of(old_row))

    def get_message(self):
        return self.driver.find_element(By.ID, "message").text

    def wait_for_message(self, expected):
        self.wait.until(
            EC.text_to_be_present_in_element(
                (By.ID, "message"), expected
            )
        )
        return self.get_message()
