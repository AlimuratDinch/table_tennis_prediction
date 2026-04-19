import re

from bs4 import BeautifulSoup

from table_tennis_prediction.utils.common import setup_logger
from table_tennis_prediction.wep_scrapping.webpage_extractors.base.base_scrapper import \
    BaseScraper

logger = setup_logger(name="player_profile_scraper", level="INFO")


class PlayerProfileScraper(BaseScraper):
    """
    Scraper for extracting player profile information
    """

    def extract_player_profile(self):
        """
        Extracts player profile data from the current page

        Returns:
            dict: Player information extracted from page
        """

        soup = BeautifulSoup(self.driver.page_source, "html.parser")

        row = soup.find("tr", class_="fabrik_row")

        if not row:
            logger.error("No player row found.")
            return None

        name_cell = row.find("td", class_="vw_profiles___name")
        name_text = name_cell.get_text(strip=True) if name_cell else ""
        name_clean = re.sub(r"\(#\d+\)", "", name_text).strip()

        profile_cell = row.find("td", class_="vw_profiles___profile")
        profile = profile_cell.get_text("\n", strip=True) if profile_cell else ""

        career = self._get_text(row, "vw_profiles___career_stats")
        ytd = self._get_text(row, "vw_profiles___ytd_stats")

        country = self._extract_country(profile_cell)

        stats = {
            "name": name_clean,
            "country": country,
            "gender": self._safe(profile, r"Gender:\s*(.*)"),
            "yob": self._safe(profile, r"Birth Year:\s*(\d+)"),
            "age": self._safe(profile, r"Age:\s*(\d+)"),
            "style": self._safe(profile, r"Style:\s*(.*)"),
            "rank": self._safe(profile, r"Ranking:\s*(\d+)"),
            "ranking_week": self._safe(profile, r"Week:\s*(.*)"),
            "career_best_rank": self._safe(profile, r"Career Best\*\*:\s*(\d+)"),
            "events": self._safe(career, r"Events:\s*(\d+)"),
            "matches": self._safe(career, r"Matches:\s*(\d+)"),
            "wins": self._safe(career, r"Wins:\s*(\d+)"),
            "losses": self._safe(career, r"Loses:\s*(\d+)"),
            "wtt_titles": self._safe(career, r"WTT Senior Titles:\s*(\d+)"),
            "all_titles": self._safe(career, r"All Senior Titles:\s*(\d+)"),
            "year_events": self._safe(ytd, r"Events:\s*(\d+)"),
            "year_matches": self._safe(ytd, r"Matches:\s*(\d+)"),
            "year_wins": self._safe(ytd, r"Wins:\s*(\d+)"),
            "year_losses": self._safe(ytd, r"Loses:\s*(\d+)"),
            "games": self._safe(ytd, r"Games:\s*(\d+)"),
            "points": self._safe(ytd, r"Points:\s*(\d+)"),
        }

        try:
            win = int(stats.get("wins") or 0)
            loss = int(stats.get("losses") or 0)
            stats["win_rate"] = round(win / (win + loss), 3) if (win + loss) else None
            stats["win_loss_ratio"] = round(win / loss, 3) if loss else None

        except Exception:
            stats["win_rate"] = None
            stats["win_loss_ratio"] = None

        logger.info(f"Extracted player: {stats['name']}")

        return stats

    def _get_text(self, row, class_name):
        """
        Gets text from a table cell safely

        Args:
            row: BeautifulSoup row element
            class_name (str): CSS class name

        Returns:
            str: Extracted text or empty string
        """
        node = row.find("td", class_=class_name)

        return node.get_text("\n", strip=True) if node else ""

    def _safe(self, text, pattern):
        """
        Extracts regex match safely

        Args:
            text (str): Input text
            pattern (str): Regex pattern

        Returns:
            str or None: Matched value
        """
        match = re.search(pattern, text)

        return match.group(1) if match else None

    def _extract_country(self, profile_cell):
        """
        Extracts country from profile section

        Args:
            profile_cell: BeautifulSoup element

        Returns:
            str: Country code or Unknown
        """
        if not profile_cell:
            return "Unknown"

        parts = list(profile_cell.stripped_strings)

        for part in parts:
            if part.isupper() and len(part) > 2:
                return part

        return "Unknown"
