import asyncio

from playwright.sync_api import sync_playwright

from app.services.summary import generate_summary


def detect_type(url: str):
    if "/reel/" in url:
        return "reel"

    if "/videos/" in url or "/watch/" in url:
        return "video"

    if "/photo/" in url or "photo.php" in url:
        return "photo"

    if "/posts/" in url:
        return "post"

    return "unknown"


def _resolve_facebook_url_sync(input_url: str):
    with sync_playwright() as p:
        browser = p.chromium.launch(
            headless=True,
            args=[
                "--no-sandbox",
                "--disable-dev-shm-usage",
            ],
        )

        try:
            page = browser.new_page()
            page.goto(
                input_url,
                wait_until="domcontentloaded",
                timeout=15000,
            )
            page.wait_for_timeout(3000)

            resolved_url = page.url
            title = page.title()

            return {
                "input_url": input_url,
                "resolved_url": resolved_url,
                "content_type": detect_type(resolved_url),
                "title": title,
            }

        except Exception as e:
            return {
                "input_url": input_url,
                "resolved_url": input_url,
                "content_type": "unknown",
                "title": "解析失敗",
                "error": str(e),
            }

        finally:
            browser.close()


async def resolve_facebook_url(input_url: str):
    result = await asyncio.to_thread(_resolve_facebook_url_sync, input_url)

    if result["title"] == "解析失敗":
        result["summary"] = "Facebook 解析失敗，可能是網址無效、登入限制或被 Facebook 擋下。"
        return result

    result["summary"] = await generate_summary(result["title"])

    return result