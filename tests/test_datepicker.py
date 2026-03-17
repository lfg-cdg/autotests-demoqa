from playwright.sync_api import expect


def test_select_date_by_typing(page):
    page.goto("https://demoqa.com/date-picker")

    # очищаем поле и вводим дату вручную
    page.triple_click("#datePickerMonthYearInput")
    page.fill("#datePickerMonthYearInput", "12/25/2024")
    page.keyboard.press("Enter")

    expect(page.locator("#datePickerMonthYearInput")).to_have_value("12/25/2024")


def test_select_date_first_of_month(page):
    page.goto("https://demoqa.com/date-picker")

    page.triple_click("#datePickerMonthYearInput")
    page.fill("#datePickerMonthYearInput", "01/01/2025")
    page.keyboard.press("Enter")

    expect(page.locator("#datePickerMonthYearInput")).to_have_value("01/01/2025")


def test_datepicker_field_is_visible(page):
    # базовая проверка что поле вообще на странице
    page.goto("https://demoqa.com/date-picker")

    expect(page.locator("#datePickerMonthYearInput")).to_be_visible()
    expect(page.locator("#datePickerMonthYearInput")).to_be_enabled()
