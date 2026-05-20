import os
from playwright.sync_api import Page, expect


def test_upload_and_download(page: Page):
    # File upload handling
    page.goto("https://the-internet.herokuapp.com/")

    # Generating a mock asset payload
    with open("sample.txt", "w") as f: f.write("Automation Upload Payload")

    page.locator("#file-upload").set_input_files("sample.txt")
    page.locator("#file-submit").click()
    expect(page.locator("h3")).to_have_text("File Uploaded!")
    os.remove("sample.txt")

    # File download handling
    page.goto("https://the-internet.herokuapp.com/")
    with page.expect_download() as download_info:
        page.locator("text=some-file.txt").first.click()
    download = download_info.value

    download_path = f"outputs/{download.suggested_filename}"
    download.save_as(download_path)
    assert os.path.exists(download_path) is True
