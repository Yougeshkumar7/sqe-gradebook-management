from pathlib import Path
from threading import Thread
from time import sleep

from flask import Flask
from werkzeug.serving import make_server
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.common.exceptions import StaleElementReferenceException

from src.api.app import create_app
from pages.student_page import StudentPage

app = create_app()
app.config["SCORE_DELAY"] = 1

server = make_server("127.0.0.1", 0, app, threaded=True)
thread = Thread(target=server.serve_forever, daemon=True)
thread.start()

url = f"http://127.0.0.1:{server.server_port}/"

driver = None
results = []

try:
    driver = webdriver.Chrome(
        service=Service(
            r"C:\WebDriver\chromedriver-win64\chromedriver.exe"
        )
    )

    page = StudentPage(driver)
    page.open(url)

    for trial in range(1, 6):
        roll = 200 + trial

        page.add_student("Sleep Test", roll)
        page.student_row_text(roll)
        page.add_score(roll, 80)

        sleep(0.2)

        try:
            actual = driver.find_element(
                By.ID, f"average-{roll}"
            ).text
            fixed = "PASS" if actual == "80.00" else "FAIL"
        except StaleElementReferenceException:
            fixed = "FAIL"

        page.wait_for_average(roll, 80)

        roll = 300 + trial

        page.add_student("Wait Test", roll)
        page.student_row_text(roll)
        page.add_score(roll, 80)

        actual = page.wait_for_average(roll, 80)
        explicit = "PASS" if actual == "80.00" else "FAIL"

        results.append((trial, fixed, explicit))

        print(
            f"Trial {trial}: "
            f"Fixed Sleep = {fixed} | "
            f"Explicit Wait = {explicit}"
        )

    fixed_pass = sum(r[1] == "PASS" for r in results)
    wait_pass = sum(r[2] == "PASS" for r in results)

    lines = [
        "# Lab 13 - Explicit Waits Experiment",
        "",
        "Artificial API delay: 1 second",
        "Fixed sleep duration: 0.2 seconds",
        "Explicit wait timeout: 10 seconds",
        "",
        "| Trial | Fixed Sleep | Explicit Wait |",
        "|---|---|---|"
    ]

    for trial, fixed, explicit in results:
        lines.append(f"| {trial} | {fixed} | {explicit} |")

    lines.extend([
        "",
        f"Fixed Sleep: {fixed_pass}/5 passed",
        f"Explicit Wait: {wait_pass}/5 passed",
        "",
        "Explicit waits synchronize tests with actual UI updates."
    ])

    Path("docs/selenium-notes.md").write_text(
        "\n".join(lines), encoding="utf-8"
    )

    print("\nFINAL RESULTS")
    print(f"Fixed Sleep: {fixed_pass}/5 passed")
    print(f"Explicit Wait: {wait_pass}/5 passed")
    print("Results saved to docs/selenium-notes.md")

finally:
    if driver is not None:
        driver.quit()

    server.shutdown()
    server.server_close()
