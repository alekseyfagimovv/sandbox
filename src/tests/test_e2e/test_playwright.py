import re    
from playwright.sync_api import Page, expect  

def test_has_title(page: Page): # почему мы page Page делаем
    page.goto("https://example.com") # переходим по ссылке 
    expect(page).to_have_title(re.compile("Example Domain")) # проверяем есть ли в заголовке надпись, recompile не знаю что значит

def test_add_element(page: Page): #  указываем в аргументах фикстуру page 
    page.goto("https://the-internet.herokuapp.com/add_remove_elements/") # идём на нужную страницу
    add_button = page.get_by_role("button", name="Add Element") #  находим элемент по роли и названию
    add_button.click() #  кликаем на него 
    expect(page.get_by_role("button", name="Delete")).to_be_visible()  #  проверяем локатор страницы что кнопка удалить стала видимой
 
def test_login_success(page: Page):
    page.goto("https://the-internet.herokuapp.com/login")
    page.get_by_label("Username").fill("tomsmith")
    page.get_by_label("Password").fill("SuperSecretPassword!")
    page.get_by_role("button", name="Login").click()
    expect(page.get_by_text("You logged into a secure area!")).to_be_visible() # там кстати не появляется эта надпись, а просит код с телефона 

def test_login_wrong_password(page: Page):
    page.goto("https://the-internet.herokuapp.com/login")
    page.get_by_label("Username").fill("tomsmith") 
    page.get_by_label("Password").fill("wrong_password")
    page.get_by_role("button", name="Login").click()
    expect(page.get_by_text("Your password is invalid!")).to_be_visible() # Проверяем появился ли текст на страница
    expect(page).to_have_url("https://the-internet.herokuapp.com/login") # Проверяем не изменился ли адрес страницы

def test_select_dropdown(page: Page):
    page.goto("https://the-internet.herokuapp.com/dropdown")
    page.get_by_role("combobox").select_option("Option 2")
    expect(page.get_by_role("combobox")).to_have_value("2")

def test_checkboxes(page: Page):
    page.goto("https://the-internet.herokuapp.com/checkboxes")
    page.get_by_role("checkbox").first.check()
    page.get_by_role("checkbox").last.check()
    expect(page.get_by_role("checkbox").first).to_be_checked()
    expect(page.get_by_role("checkbox").last).to_be_checked()

def test_js_confirm_accept(page: Page):
    page.goto("https://the-internet.herokuapp.com/javascript_alerts")
    page.on("dialog", lambda dialog: dialog.accept()) 
    page.get_by_role("button", name="Click for JS Confirm").click()
    expect(page.get_by_text("You clicked: Ok")).to_be_visible()

def test_multiple_windows(page: Page):
    page.goto("https://the-internet.herokuapp.com/windows")
    with page.expect_popup() as new_page_info: # оборачиваем открытие вкладки в котекстный менеджер чтобы гарантированно переключиться
        page.get_by_text("Click Here").click() #  открываем новую вкладку
    new_page = new_page_info.value #  результат смены страницы сохраняем в переменную
    expect(new_page.get_by_role("heading", name="New Window")).to_be_visible() # смотрим значение страницы 

def test_mock_response(page: Page):
    page.route("**/windows", lambda route: route.fulfill( #  что за виндовс и fulfill
        status=200,
        content_type="text/html", # это как 
        body="<h1>Hacked by AQA</h1>" # тут просто тело страницы я так понял, на продакшене тут будет реальная ссылка на 500
    ))
    page.goto("https://the-internet.herokuapp.com/windows")
    expect(page.get_by_role("heading", name="Hacked by AQA")).to_be_visible()

#  --------------------------------------------------

def test_full_auth_flow(page: Page):
    page.goto("https://the-internet.herokuapp.com/login")
    page.get_by_label("Username").fill("tomsmith") 
    page.get_by_label("Password").fill("SuperSecretPassword!")
    page.get_by_role("button", name="Login").click()
    expect(page).to_have_url("https://the-internet.herokuapp.com/secure") 
    expect(page.get_by_text("You logged into a secure area!")).to_be_visible()
    page.get_by_role("link", name="Logout").click()
    expect(page.get_by_role("heading", name="Login Page")).to_be_visible()

def test_dynamic_loading(page: Page):
    page.goto("https://the-internet.herokuapp.com/dynamic_loading/1")
    page.get_by_role("button", name="Start").click()
    expect(page.get_by_role("heading", name="Hello World!")).to_be_visible(timeout=10000)