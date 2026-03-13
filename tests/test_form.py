from playwright.sync_api import expect


def test_fill_form_successfully(page):
    page.goto("https://demoqa.com/automation-practice-form")

    page.fill("#firstName", "Алексей")
    page.fill("#lastName", "Иванов")
    page.fill("#userEmail", "test@example.com")
    page.click("label[for='gender-radio-1']")
    page.fill("#userNumber", "9001234567")

    page.click("#submit")

    expect(page.locator("#example-modal-sizes-title-lg")).to_be_visible()
    expect(page.locator("#example-modal-sizes-title-lg")).to_have_text("Thanks for submitting the form")


def test_form_required_fields_highlighted(page):
    # отправляем пустую форму — обязательные поля должны подсветиться красным
    page.goto("https://demoqa.com/automation-practice-form")
    page.click("#submit")

    expect(page.locator("#firstName")).to_have_css("border-color", "rgb(220, 53, 69)")
    expect(page.locator("#lastName")).to_have_css("border-color", "rgb(220, 53, 69)")
    expect(page.locator("#userNumber")).to_have_css("border-color", "rgb(220, 53, 69)")


def test_form_invalid_email(page):
    page.goto("https://demoqa.com/automation-practice-form")

    page.fill("#firstName", "Тест")
    page.fill("#lastName", "Тестов")
    page.fill("#userEmail", "не_email")
    page.click("label[for='gender-radio-1']")
    page.fill("#userNumber", "9001234567")
    page.click("#submit")

    # модальное окно не должно появиться при невалидном email
    expect(page.locator("#example-modal-sizes-title-lg")).not_to_be_visible()


def test_form_modal_shows_submitted_name(page):
    page.goto("https://demoqa.com/automation-practice-form")

    page.fill("#firstName", "Мария")
    page.fill("#lastName", "Смирнова")
    page.fill("#userEmail", "maria@test.com")
    page.click("label[for='gender-radio-2']")
    page.fill("#userNumber", "9009876543")
    page.click("#submit")

    expect(page.locator(".table-responsive")).to_contain_text("Мария Смирнова")
