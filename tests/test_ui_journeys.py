import os
from pathlib import Path
from threading import Thread

import pytest
from flask import request
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from werkzeug.serving import make_server

from src.api.app import create_app
from pages.student_page import StudentPage


@pytest.fixture
def live_server():
    app = create_app()
    post_requests = []

    @app.before_request
    def record_requests():
        if request.method == "POST":
            post_requests.append(request.path)

    server = make_server(
        "127.0.0.1", 0, app, threaded=True
    )

    thread = Thread(
        target=server.serve_forever, daemon=True
    )
    thread.start()

    yield (
        f"http://127.0.0.1:{server.server_port}/",
        post_requests
    )

    server.shutdown()
    server.server_close()
    thread.join()


@pytest.fixture
def driver():
    options = Options()
    options.add_argument("--window-size=1280,900")

    if os.getenv("GRADEBOOK_HEADLESS") == "1":
        options.add_argument("--headless=new")

    driver_path = Path(
        r"C:\WebDriver\chromedriver-win64\chromedriver.exe"
    )

    if driver_path.is_file():
        browser = webdriver.Chrome(
            service=Service(str(driver_path)),
            options=options
        )
    else:
        browser = webdriver.Chrome(options=options)

    yield browser
    browser.quit()


@pytest.fixture
def page(driver, live_server):
    student_page = StudentPage(driver)
    student_page.open(live_server[0])
    return student_page


def test_add_student(page):
    page.add_student("Ali", 101)

    row = page.student_row_text(101)

    assert "Ali" in row
    assert "101" in row
    assert page.get_average_display(101) == "0.00"


def test_average_updates(page):
    page.add_student("Ahmed", 102)
    page.student_row_text(102)

    old_row = page.add_score(102, 80)
    page.wait_for_row_refresh(old_row)

    assert page.wait_for_average(102, 80) == "80.00"

    old_row = page.add_score(102, 90)
    page.wait_for_row_refresh(old_row)

    assert page.wait_for_average(102, 85) == "85.00"


def test_empty_name_validation(page, live_server):
    post_requests = live_server[1]

    page.add_student("", 103)

    message = page.wait_for_message(
        "Student name is required"
    )

    assert message == "Student name is required"
    assert "/students" not in post_requests


def test_seventh_score_blocked(page, live_server):
    post_requests = live_server[1]

    page.add_student("Hassan", 104)
    page.student_row_text(104)

    for score in [70, 75, 80, 85, 90, 95]:
        old_row = page.add_score(104, score)
        page.wait_for_row_refresh(old_row)

    assert page.get_average_display(104) == "82.50"

    page.add_score(104, 100)

    message = page.wait_for_message(
        "Maximum 6 scores allowed"
    )

    assert message == "Maximum 6 scores allowed"

    assert post_requests.count(
        "/students/104/scores"
    ) == 6

    assert page.get_average_display(104) == "82.50"
