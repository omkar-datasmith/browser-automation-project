# requirements.txt
# fastapi uvicorn playwright sqlite3 asyncio

# ── server.py ──────────────────────────────────────────────────────────────
from fastapi import FastAPI
from pydantic import BaseModel
import asyncio, json, sqlite3, random, time
from playwright.async_api import async_playwright

app = FastAPI()

# ── Database Setup ──────────────────────────────────────────────────────────
def init_db():
    conn = sqlite3.connect("bot_log.db")
    c = conn.cursor()
    c.execute("""
        CREATE TABLE IF NOT EXISTS commented_posts (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            post_id TEXT UNIQUE,
            platform TEXT,
            comment TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)
    conn.commit()
    conn.close()

init_db()

def is_already_commented(post_id: str, platform: str) -> bool:
    conn = sqlite3.connect("bot_log.db")
    c = conn.cursor()
    c.execute(
        "SELECT id FROM commented_posts WHERE post_id=? AND platform=?",
        (post_id, platform)
    )
    result = c.fetchone()
    conn.close()
    return result is not None

def log_comment(post_id: str, platform: str, comment: str):
    conn = sqlite3.connect("bot_log.db")
    c = conn.cursor()
    c.execute(
        "INSERT OR IGNORE INTO commented_posts (post_id, platform, comment) VALUES (?,?,?)",
        (post_id, platform, comment)
    )
    conn.commit()
    conn.close()

# ── Human-like Helpers ──────────────────────────────────────────────────────
async def human_type(page, selector: str, text: str):
    """Types text character by character with random delays."""
    await page.click(selector)
    for char in text:
        await page.keyboard.type(char)
        await asyncio.sleep(random.uniform(0.04, 0.18))

async def human_scroll(page, times: int = 3):
    """Scrolls randomly to simulate reading."""
    for _ in range(times):
        scroll_px = random.randint(200, 600)
        await page.mouse.wheel(0, scroll_px)
        await asyncio.sleep(random.uniform(0.8, 2.5))

async def random_delay(min_s=2.0, max_s=6.0):
    await asyncio.sleep(random.uniform(min_s, max_s))

# ── LinkedIn Bot ────────────────────────────────────────────────────────────
async def run_linkedin_bot(comment: str) -> dict:
    keywords = ["hiring developer", "looking for freelancer", "need developer"]
    
    async with async_playwright() as p:
        browser = await p.chromium.launch_persistent_context(
            user_data_dir="./sessions/linkedin",
            headless=False,  # Set True in production
            args=["--no-sandbox"],
        )
        page = browser.pages[0] if browser.pages else await browser.new_page()
        
        results = []
        
        for keyword in keywords[:2]:  # Limit to 2 keywords per run
            await page.goto(
                f"https://www.linkedin.com/search/results/content/?keywords={keyword.replace(' ', '%20')}&datePosted=past-24h",
                wait_until="networkidle"
            )
            await random_delay(3, 7)
            await human_scroll(page, times=random.randint(2, 4))
            
            # Find post containers
            posts = await page.query_selector_all(".feed-shared-update-v2")
            
            commented_count = 0
            for post in posts[:5]:  # Max 5 posts per keyword
                try:
                    # Extract post ID from data attribute
                    post_id = await post.get_attribute("data-urn") or ""
                    if not post_id or is_already_commented(post_id, "linkedin"):
                        continue
                    
                    # Daily limit check
                    if commented_count >= 3:
                        break
                    
                    # Click comment button
                    comment_btn = await post.query_selector(
                        "button[aria-label*='comment'], .comment-button"
                    )
                    if not comment_btn:
                        continue
                    
                    await comment_btn.click()
                    await random_delay(1.5, 3.0)
                    
                    # Find comment input
                    comment_box = await post.query_selector(
                        ".comments-comment-box__form-container .ql-editor, "
                        "[contenteditable='true']"
                    )
                    if not comment_box:
                        continue
                    
                    await human_type(page, ".ql-editor", comment)
                    await random_delay(1.0, 2.5)
                    
                    # Submit
                    submit_btn = await post.query_selector(
                        "button.comments-comment-box__submit-button"
                    )
                    if submit_btn:
                        await submit_btn.click()
                        await random_delay(2.0, 4.0)
                        log_comment(post_id, "linkedin", comment)
                        commented_count += 1
                        results.append({"post_id": post_id, "status": "commented"})
                        
                except Exception as e:
                    results.append({"error": str(e)})
                    continue
                
                # Inter-post delay
                await random_delay(15, 45)
        
        await browser.close()
        return {"platform": "linkedin", "results": results}

# ── X (Twitter) Bot ─────────────────────────────────────────────────────────
async def run_twitter_bot(comment: str) -> dict:
    search_queries = ["hiring developer freelancer", "need react developer"]
    
    async with async_playwright() as p:
        browser = await p.chromium.launch_persistent_context(
            user_data_dir="./sessions/twitter",
            headless=False,
            args=["--no-sandbox"],
        )
        page = browser.pages[0] if browser.pages else await browser.new_page()
        
        results = []
        
        for query in search_queries[:1]:
            encoded = query.replace(" ", "%20")
            await page.goto(
                f"https://twitter.com/search?q={encoded}&f=live",
                wait_until="networkidle"
            )
            await random_delay(4, 8)
            await human_scroll(page, times=random.randint(2, 3))
            
            # Find tweets
            tweets = await page.query_selector_all('[data-testid="tweet"]')
            
            replied_count = 0
            for tweet in tweets[:3]:
                try:
                    # Get tweet link as ID
                    link_el = await tweet.query_selector('a[href*="/status/"]')
                    href = await link_el.get_attribute("href") if link_el else ""
                    tweet_id = href.split("/status/")[-1].split("?")[0] if "/status/" in href else ""
                    
                    if not tweet_id or is_already_commented(tweet_id, "twitter"):
                        continue
                    if replied_count >= 2:
                        break
                    
                    # Click reply button
                    reply_btn = await tweet.query_selector('[data-testid="reply"]')
                    if not reply_btn:
                        continue
                    
                    await reply_btn.click()
                    await random_delay(2.0, 4.0)
                    
                    # Type reply in modal
                    reply_box = await page.query_selector(
                        '[data-testid="tweetTextarea_0"]'
                    )
                    if not reply_box:
                        continue
                    
                    await reply_box.click()
                    for char in comment[:280]:  # Twitter char limit
                        await page.keyboard.type(char)
                        await asyncio.sleep(random.uniform(0.05, 0.15))
                    
                    await random_delay(1.5, 3.0)
                    
                    # Submit
                    send_btn = await page.query_selector(
                        '[data-testid="tweetButton"]'
                    )
                    if send_btn:
                        await send_btn.click()
                        await random_delay(3.0, 6.0)
                        log_comment(tweet_id, "twitter", comment)
                        replied_count += 1
                        results.append({"tweet_id": tweet_id, "status": "replied"})
                        
                except Exception as e:
                    results.append({"error": str(e)})
                    continue
                
                await random_delay(20, 60)  # Long pause between replies
        
        await browser.close()
        return {"platform": "twitter", "results": results}

# ── FastAPI Endpoint ─────────────────────────────────────────────────────────
class BotRequest(BaseModel):
    comment: str
    platform: str = "both"  # "linkedin", "twitter", or "both"

@app.post("/run-bot")
async def run_bot(req: BotRequest):
    try:
        results = {}
        if req.platform in ("linkedin", "both"):
            results["linkedin"] = await run_linkedin_bot(req.comment)
        if req.platform in ("twitter", "both"):
            results["twitter"] = await run_twitter_bot(req.comment)
        return {"status": "success", "results": results}
    except Exception as e:
        return {"status": "error", "message": str(e)}

# ── Run: uvicorn server:app --host 127.0.0.1 --port 8000 ────────────────────