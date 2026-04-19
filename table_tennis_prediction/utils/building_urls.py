import time
from urllib.parse import quote

from bs4 import BeautifulSoup
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


def build_match_urls(config, tournament_key, match_type_key, stage_structure):
    """
    Builds match URLs based on tournament info and stage structure

    Args:
        config (dict): Contains base URL, event IDs and match types
        tournament_key (str): Key to get the tournament ID
        match_type_key (str): Key to get the match type
        stage_structure (dict): Stage codes with number of matches

    Returns:
        list: List of match URLs (strings)
    """

    base_url = config["wordworldtennis"]["wordworldtennis_web_url"]

    event_id = config["wordworldtennis"]["tournaments_event_ids"][tournament_key]
    match_type = config["wordworldtennis"]["match_types"][match_type_key]

    urls = []

    for stage_code, match_count in stage_structure.items():

        for i in range(1, match_count + 1):

            match_number = i * 100

            doc_code = f"{match_type}-----------" f"{stage_code}{match_number:06d}" f"----------"

            url = (
                f"{base_url}/PostMatchCenter?"
                f"eventId={event_id}&"
                f"docCode={doc_code}&"
                f"type=official"
            )

            urls.append(url)

    return urls


def build_player_profile_urls(driver, entry_list_url: str, start_rank: int = 1, end_rank: int = 100):
    """
    Extracts player profile URLs from the entry list page

    Args:
        driver: Selenium WebDriver
        entry_list_url (str): URL of the entry list page
        start_rank (int): First rank to include
        end_rank (int): Last rank to include

    Returns:
        list: List of player profile URLs (strings)
    """

    driver.get(entry_list_url)

    urls = []
    current_rank = 1

    while current_rank <= end_rank:
        WebDriverWait(driver, 10).until(
            EC.presence_of_all_elements_located((By.CSS_SELECTOR, "tr.fabrik_row"))
        )

        soup = BeautifulSoup(driver.page_source, "html.parser")
        rows = soup.select("tr.fabrik_row")

        for row in rows:

            if current_rank < start_rank:
                current_rank += 1
                continue

            if current_rank > end_rank:
                break

            link = row.select_one("td.fab_rank_ms___Name a")
            if not link:
                current_rank += 1
                continue

            href = link.get("href")
            full_url = "https://results.ittf.link" + href.replace("/../", "/")

            if "vw_profiles___player_id_raw=" not in full_url:
                current_rank += 1
                continue

            player_id = full_url.split("vw_profiles___player_id_raw=")[1].split("&")[0]
            name = full_url.split("vw_profiles___Name_raw=")[1].split("&")[0]

            name = quote(name)

            profile_url = (
                "https://results.ittf.link/index.php/player-profile/list/60"
                f"?resetfilters=1&vw_profiles___player_id_raw={player_id}"
                f"&vw_profiles___Name_raw={name}"
            )

            urls.append(profile_url)
            current_rank += 1

        if current_rank > end_rank:
            break

        try:
            next_button = WebDriverWait(driver, 10).until(
                EC.element_to_be_clickable((By.XPATH, "//a[contains(text(), 'Next')]"))
            )

            driver.execute_script("arguments[0].scrollIntoView(true);", next_button)
            time.sleep(1)

            next_button.click()

            # wait for page to refresh
            time.sleep(2)

        except Exception:
            break

    return urls
