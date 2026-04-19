import time

import pandas as pd
from selenium import webdriver
from selenium.common.exceptions import TimeoutException, WebDriverException
from selenium.webdriver.common.by import By
from urllib3.exceptions import ReadTimeoutError

from table_tennis_prediction.dataframe_transformers.player_profile_dataframe_cleaner import \
    PlayerProfileDataFrameCleaner
from table_tennis_prediction.statistics_information_loaders.player_profile_loader import \
    PlayerProfileLoader
from table_tennis_prediction.utils.building_urls import \
    build_player_profile_urls
from table_tennis_prediction.utils.common import read_yaml, setup_logger
from table_tennis_prediction.wep_scrapping.webpage_extractors.player_profile_scrapper import \
    PlayerProfileScraper

logger = setup_logger(name="player_profile", level="INFO")

WEB_SCRAPE_CONFIG_PATH = "configs/web_url_config.yaml"

config = read_yaml(path=WEB_SCRAPE_CONFIG_PATH)
LIST_OF_ALL_PLAYERS_URL = config["results_ittf"]["players_list_url"]


driver = webdriver.Chrome()

# Build all player URLs
player_urls = build_player_profile_urls(
    driver, entry_list_url=LIST_OF_ALL_PLAYERS_URL, start_rank=1, end_rank=751
)

all_players_data = []

loader = PlayerProfileLoader()

scraper = PlayerProfileScraper(driver=driver)

MAX_RETRIES = 99
RETRY_WAIT = 11

for idx, url in enumerate(player_urls, start=1):

    logger.info(f"\n[{idx}/{len(player_urls)}] Scraping {url}")

    attempt = 0
    success = False

    while attempt < MAX_RETRIES and not success:

        try:
            # Extract
            scraper.load_page(url)
            scraper.wait_for_element(By.CLASS_NAME, "fabrik_row")

            raw_record = scraper.extract_player_profile()
            if not raw_record:
                raise ValueError("Empty record returned")

            # Clean
            raw_df = pd.DataFrame([raw_record])
            clean_df = PlayerProfileDataFrameCleaner(raw_df).clean()

            # Load
            loader.load(clean_df)
            success = True

            logger.info(f"Success on attempt {attempt + 1}")

        except TimeoutException as e:
            attempt += 1
            logger.warning(f"Timeout retry {attempt}/{MAX_RETRIES}: {e}")
            time.sleep(RETRY_WAIT)

        except WebDriverException as e:
            attempt += 1
            logger.warning(
                f"WebDriver error, restarting driver ({attempt}/{MAX_RETRIES}): {e}"
            )

            try:
                scraper.close()
                driver = webdriver.Chrome()
                scraper = PlayerProfileScraper(driver=driver)
            except Exception:
                logger.warning("Driver restart failed")

            time.sleep(RETRY_WAIT)

        except ReadTimeoutError as e:
            attempt += 1
            logger.warning(f"Read timeout {attempt}/{MAX_RETRIES}: {e}")
            time.sleep(RETRY_WAIT)

        except Exception as e:
            attempt += 1
            logger.error(f"Unexpected error {attempt}/{MAX_RETRIES}: {e}")
            time.sleep(RETRY_WAIT)

    if not success:
        logger.error(f"Failed to scrape after {attempt} attempts: {url}")

# Cleanup
scraper.close()
