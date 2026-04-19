import time
import uuid

import pandas as pd
from bs4 import BeautifulSoup
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from table_tennis_prediction.utils.common import setup_logger
from table_tennis_prediction.wep_scrapping.webpage_extractors.base.base_scrapper import \
    BaseScraper

logger = setup_logger(name="head_to_head_scrapper", level="INFO")


class HeadToHeadScraper(BaseScraper):
    """
    Scraper for head to head match statistics
    """

    def __init__(self, url):
        super().__init__(url)

    def extract_head_to_head(self):
        """
        Extracts head to head match data from page

        Returns:
            DataFrame: Parsed match statistics or None if failure
        """

        try:
            WebDriverWait(self.driver, 10).until(
                EC.presence_of_all_elements_located((By.CSS_SELECTOR, "span.tabHeader"))
            )

            soup = BeautifulSoup(self.driver.page_source, "html.parser")

            player1, player2 = self._parse_players(soup)

            set_headers = self._get_game_tabs(soup)

            logger.info(f"Players: {player1} vs {player2}")
            logger.info(f"Game tabs detected: {set_headers}")

            data = []
            failed_tabs = []

            for set_name in set_headers:

                logger.info(f"Processing {set_name}")

                clicked = self._click_tab(set_name)

                if not clicked or not self._is_correct_table(set_name):
                    logger.warning(f"Tab failed (first pass): {set_name}")
                    failed_tabs.append(set_name)
                    continue

                WebDriverWait(self.driver, 10).until(
                    EC.presence_of_element_located(
                        (By.CSS_SELECTOR, "table.match_inner_stats_mobile tr")
                    )
                )

                time.sleep(0.4)

                fresh_soup = BeautifulSoup(self.driver.page_source, "html.parser")
                rows = self._get_rows(fresh_soup)

                data.extend(self._build_rows(rows, player1, player2, set_name))

            if failed_tabs:
                logger.info(f"Retrying failed tabs: {failed_tabs}")

            for set_name in failed_tabs:

                logger.info(f"Retrying {set_name}")

                clicked = self._click_tab(set_name)

                if not clicked or not self._is_correct_table(set_name):
                    logger.warning(f"Tab permanently failed: {set_name}")
                    continue

                WebDriverWait(self.driver, 10).until(
                    EC.presence_of_element_located(
                        (By.CSS_SELECTOR, "table.match_inner_stats_mobile tr")
                    )
                )

                time.sleep(0.4)

                fresh_soup = BeautifulSoup(self.driver.page_source, "html.parser")
                rows = self._get_rows(fresh_soup)

                data.extend(self._build_rows(rows, player1, player2, set_name))

            return pd.DataFrame(data)

        except Exception:
            logger.error("Error during extraction", exc_info=True)
            return None

    def _parse_players(self, soup):
        """
        Extracts player names from page

        Args:
            soup (BeautifulSoup): Parsed HTML

        Returns:
            tuple: Player 1 and Player 2 names
        """

        players = soup.find_all("span", class_="org_code_ple_name_2")

        if len(players) < 2:
            logger.error("Could not find player names.")
            return None, None

        return (players[0].get_text(strip=True), players[1].get_text(strip=True))

    def _get_game_tabs(self, soup):
        """
        Gets available game tabs from page

        Args:
            soup (BeautifulSoup): Parsed HTML

        Returns:
            list: Unique tab names
        """
        headers = []

        for header in soup.select("span.tabHeader"):

            if header.get("hidden") is not None:
                continue

            text = header.get_text(strip=True)

            if text.startswith("G") and text[1:].isdigit():
                headers.append(text)

        # Remove duplicates while preserving order
        seen = set()
        unique = []

        for header in headers:
            if header not in seen:
                seen.add(header)
                unique.append(header)

        return unique

    def _get_active_tab(self):
        """
        Returns currently active tab

        Returns:
            str: Active tab name or None
        """
        try:
            active = self.driver.find_element(By.CSS_SELECTOR, "span.tabHeader_active")
            return active.text.strip()

        except Exception:
            return None

    def _is_correct_table(self, expected_tab):
        """
        Checks if displayed table matches expected tab

        Args:
            expected_tab (str): Expected tab name

        Returns:
            bool: True if correct table is shown
        """
        try:
            # Read header row inside table
            soup = BeautifulSoup(self.driver.page_source, "html.parser")

            header = soup.select_one("table.match_inner_stats_mobile span.tabHeader_active")

            if not header:
                return False

            active_tab = header.get_text(strip=True)

            return active_tab == expected_tab

        except Exception:
            return False

    def _click_tab(self, tab_name):
        """
        Clicks on a tab and waits for it to load

        Args:
            tab_name (str): Tab to click

        Returns:
            bool: True if click successful
        """

        tabs = WebDriverWait(self.driver, 10).until(
            EC.presence_of_all_elements_located((By.CSS_SELECTOR, "span.tabHeader"))
        )

        target = None

        for tab in tabs:
            if tab.get_attribute("hidden") is not None:
                continue
            if tab.text.strip() == tab_name:
                target = tab
                break

        if not target:
            logger.warning(f"Tab not found: {tab_name}")
            return False

        self.driver.execute_script("arguments[0].scrollIntoView(true);", target)
        self.driver.execute_script("arguments[0].click();", target)

        try:
            # Wait until the tab is active
            WebDriverWait(self.driver, 10).until(lambda d: tab_name == self._get_active_tab())

            # Wait until table is consistent with the tab
            WebDriverWait(self.driver, 10).until(lambda d: self._is_correct_table(tab_name))

            time.sleep(1.5)

        except Exception:
            logger.warning(f"Tab '{tab_name}' failed validation")
            return False

        return True

    def _get_rows(self, soup):
        """
        Extracts table rows from page

        Args:
            soup (BeautifulSoup): Parsed HTML

        Returns:
            list: Table rows
        """
        return soup.select("table.match_inner_stats_mobile tr")

    def _build_rows(self, rows, player1, player2, set_name):
        """
        Builds structured rows from table data

        Args:
            rows (list): Table rows
            player1 (str): First player name
            player2 (str): Second player name
            set_name (str): Set name

        Returns:
            list: Structured match data
        """

        data = []

        def clean(cell_value):
            cell_value = cell_value.strip()
            if cell_value in ["-", "", None]:
                return None

            return cell_value

        for row in rows:
            cols = row.find_all("td")

            if len(cols) != 3:
                continue

            metric = cols[1].get_text(strip=True)
            p1_value = clean(cols[0].get_text())
            p2_value = clean(cols[2].get_text())

            data.append(
                {
                    "Player": player1,
                    "Opponent": player2,
                    "Set": set_name,
                    "Metric": metric,
                    "Value": p1_value,
                }
            )

            data.append(
                {
                    "Player": player2,
                    "Opponent": player1,
                    "Set": set_name,
                    "Metric": metric,
                    "Value": p2_value,
                }
            )

        return data

    def extract_match_metadata(self):
        """
        Extracts match metadata like tournament and stage

        Returns:
            tuple: match_id, tournament, match_type, tournament_stage
        """

        soup = BeautifulSoup(self.driver.page_source, "html.parser")

        title = soup.find("h2", class_="match_center_event_text")
        tournament = title.get_text(strip=True) if title else "Unknown Tournament"

        subevent = soup.find("h4", class_="subevent_desc_text")

        if subevent:
            text = subevent.get_text(strip=True)
            if " - " in text:
                match_type, tournament_stage = text.split(" - ", 1)
            else:
                match_type, tournament_stage = text, "Unknown Stage"
        else:
            match_type, tournament_stage = "Unknown Type", "Unknown Stage"

        match_id = str(uuid.uuid4())

        logger.info(f"Tournament: {tournament}")
        logger.info(f"Match Type: {match_type}")
        logger.info(f"Stage: {tournament_stage}")
        logger.info(f"Match ID: {match_id}")

        return match_id, tournament, match_type, tournament_stage

    def to_wide(self, df, match_id, tournament, match_type, tournament_stage):
        """
        Converts long format dataframe to wide format

        Args:
            df (DataFrame): Long format data
            match_id (str): Match identifier
            tournament (str): Tournament name
            match_type (str): Match type
            tournament_stage (str): Stage of tournament

        Returns:
            DataFrame: Wide format dataset
        """

        if df is None or df.empty:
            logger.warning("Empty dataframe received in to_wide()")

            return None

        df["Metric"] = df["Metric"].str.lower().str.replace(" ", "_")
        df["Set"] = df["Set"].str.lower()

        df["Feature"] = df["Set"] + "_" + df["Metric"]

        wide = df.pivot_table(
            index=["Player", "Opponent"],
            columns="Feature",
            values="Value",
            aggfunc="first",
        ).reset_index()

        wide.columns.name = None
        wide["match_points_won"] = None

        wide.insert(0, "match_id", match_id)
        wide.insert(1, "tournament", tournament)
        wide.insert(2, "match_type", match_type)
        wide.insert(3, "tournament_stage", tournament_stage)

        wide["match_result"] = None

        logger.info(f"Wide format created: {wide.shape}")

        return wide
