import allure
from allure_commons.types import AttachmentType


def add_screenshot(browser):
    png = browser.driver.get_screenshot_as_png()
    allure.attach(body=png, name='screenshot', attachment_type=AttachmentType.PNG, extension='.png')


def add_logs(browser):
    try:
        if hasattr(browser.driver, 'get_log'):
            logs = browser.driver.get_log(log_type='browser')
            allure.attach(
                '\n'.join(log['message'] for log in logs),
                name='browser_logs',
                attachment_type=allure.attachment_type.TEXT
            )
        else:
            allure.attach(
                'Browser logs not available',
                name='browser_logs',
                attachment_type=allure.attachment_type.TEXT
            )
    except Exception as e:
        allure.attach(
            f'Failed to get browser logs: {str(e)}',
            name='browser_logs_error',
            attachment_type=allure.attachment_type.TEXT
        )


def add_html(browser):
    html = browser.driver.page_source
    allure.attach(html, 'page_source', AttachmentType.HTML, '.html')


def add_video(browser):
    video_url = "https://selenoid.autotests.cloud/video/" + browser.driver.session_id + ".mp4"
    html = "<html><body><video width='100%' height='100%' controls autoplay><source src='" \
           + video_url \
           + "' type='video/mp4'></video></body></html>"
    allure.attach(html, 'video_' + browser.driver.session_id, AttachmentType.HTML, '.html')