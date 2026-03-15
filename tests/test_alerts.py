from playwright.sync_api import expect


# этот тест писал долго — не сразу понял как работает dialog
# playwright перехватывает alert до того как он появился, поэтому
# on("dialog") надо вешать ДО клика, иначе тест падает

def test_js_alert_accept(page):
    page.goto("https://demoqa.com/alerts")

    page.on("dialog", lambda dialog: dialog.accept())
    page.click("#alertButton")

    # после принятия alert — просто проверяем что ничего не сломалось
    expect(page.locator("#alertButton")).to_be_visible()


def test_confirm_box_accept(page):
    page.goto("https://demoqa.com/alerts")

    page.on("dialog", lambda dialog: dialog.accept())
    page.click("#confirmButton")

    expect(page.locator("#confirmResult")).to_have_text("You selected Ok")


def test_confirm_box_dismiss(page):
    page.goto("https://demoqa.com/alerts")

    page.on("dialog", lambda dialog: dialog.dismiss())
    page.click("#confirmButton")

    expect(page.locator("#confirmResult")).to_have_text("You selected Cancel")


def test_prompt_alert_with_input(page):
    page.goto("https://demoqa.com/alerts")

    # accept с текстом — передаём значение в prompt
    page.on("dialog", lambda dialog: dialog.accept("QA Engineer"))
    page.click("#promtButton")

    expect(page.locator("#promptResult")).to_have_text("You entered QA Engineer")
