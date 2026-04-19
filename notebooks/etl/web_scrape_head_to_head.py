from selenium.webdriver.common.by import By

from table_tennis_prediction.dataframe_transformers.head_to_head_dataframe_cleaner import \
    HeadToHeadDataFrameCleaner
from table_tennis_prediction.statistics_information_loaders.head_to_head_loader import \
    HeadToHeadLoader
from table_tennis_prediction.utils.building_urls import build_match_urls
from table_tennis_prediction.utils.common import read_yaml, setup_logger
from table_tennis_prediction.wep_scrapping.webpage_extractors.head_to_head_scraper import \
    HeadToHeadScraper

logger = setup_logger(name="head_to_head_pipeline", level="INFO")

WEB_SCRAPE_CONFIG_PATH = "configs/web_url_config.yaml"
config = read_yaml(path=WEB_SCRAPE_CONFIG_PATH)

tournament_key = "wtt_contender_muscat_2026"
match_type_key = "man_singles"

tournament_keys = [
    "singapore_smash_2026_presented_by_resorts_world_sentosa",
    "wtt_champions_incheon_2026_presented_by_aito",
    "wtt_contender_tunis_2026",
    "wtt_contender_taiyuan_2026",
    "wtt_champions_doha_2026",
    "wtt_feeder_vadodara_2026",
    "wtt_star_contender_doha_2026",
    "wtt_contender_muscat_2026",
    "wtt_feeder_doha_2026",
    "wtt_feeder_lille_2026",
    "wtt_feeder_cappadocia_2026",
    "wtt_star_contender_chennai_2026",
    "wtt_feeder_dusseldorf_2026",
    "wtt_feeder_otocec_2026",
    "wtt_feeder_varazdin_2026",
    "wtt_feeder_cappadocia_2_2026",
    "wtt_feeder_havirov_2026",
    "wtt_star_contender_doha_2025",
    "wtt_star_contender_muscat_2025",
    "singapore_smash_2025",
    "wtt_feeder_doha_2025",
    "wtt_feeder_dusseldorf_2025",
    "wtt_feeder_cappadocia_2025",
    "wtt_champions_chongqing_2025",
    "wtt_feeder_otocec_2025",
    "wtt_feeder_otocec_2_2025",
    "wtt_champions_incheon_2025",
    "wtt_feeder_havirov_2025",
    "wtt_contender_taiyuan_2025",
    "wtt_contender_tunis_2025",
    "wtt_feeder_manchester_2025",
    "wtt_feeder_prishtina_2025",
    "wtt_contender_skopje_2025",
    "wtt_star_contender_ljubljana_2025",
    "wtt_contender_zagreb_2025",
    "united_states_smash_2025",
    "wtt_contender_lagos_2025",
    "wtt_contender_buenos_aires_2025",
    "wtt_star_contender_foz_do_lguacu_2025",
    "wtt_feeder_spokane_2025",
    "wtt_champions_yokohama_2025",
    "wtt_feeder_spokane_2_2025",
    "wtt_feeder_vientiane_2025",
    "europe_smash_2025",
    "wtt_feeder_panagyurishte_2025",
    "wtt_feeder_olomouc_2025",
    "wtt_contender_almaty_2025",
    "wtt_champions_macao_2025",
    "wtt_feeder_istanbul_2025",
    "wtt_feeder_cappadocia_2_2025",
    "china_smash_2025",
    "wtt_star_contender_london_2025",
    "wtt_champions_montpellier_2025",
    "wtt_champions_frankfurt_2025",
    "wtt_feeder_vila_nova_de_gaia_2025",
    "wtt_feeder_gdansk_2025",
    "wtt_star_contender_muscat_2_2025",
    "wtt_feeder_dusseldorf_2_2025",
    "wtt_feeder_parma_2025",
    "wtt_finals_hong_kong_2025",
    "wtt_finals_men_doha_2023",
    "wtt_star_contender_doha_2024",
    "wtt_contender_doha_2024",
    "wtt_star_contender_goa_2024",
    "singapore_smash_2024",
    "wtt_champions_incheon_2024",
    "saudi_smash_2024",
    "wtt_contender_rio_de_janeiro_2024",
    "wtt_contender_taiyuan_2024",
    "wtt_contender_mendoza_2024",
    "wtt_champions_chongqing_2024",
    "wtt_contender_zagreb_2024",
    "wtt_star_contender_ljubljana_2024",
    "wtt_contender_lagos_2024",
    "wtt_contender_tunis_2024",
    "wtt_star_contender_bangkok_2024",
    "wtt_contender_lima_2024",
    "wtt_contender_almaty_2024",
    "wtt_champions_macao_2024",
    "china_smash_2024",
    "wtt_champions_montpellier_2024",
    "wtt_contender_muscat_2024",
    "wtt_champions_frankfurt_2024",
    "wtt_finals_fukuoka_2024",
    "wtt_feeder_corpus_christi_2024",
    "wtt_feeder_manchester_2024",
    "wtt_feeder_beirut_2024",
    "wtt_feeder_beirut_2_2024",
    "wtt_feeder_otocec_2024",
    "wtt_feeder_varazdin_2024",
    "wtt_feeder_dusseldorf_2024",
    "wtt_feeder_havirov_2024",
    "wtt_feeder_cappadocia_2024",
    "wtt_feeder_olomouc_2024",
    "wtt_feeder_muscat_2024",
    "wtt_feeder_panagyurishte_2024",
    "wtt_feeder_halmstad_2024",
    "wtt_feeder_doha_2024",
    "wtt_feeder_cagliari_2024",
    "wtt_feeder_prishtina_2024",
    "wtt_feeder_caracas_2024",
    "wtt_feeder_dusseldorf_2_2024",
    "wtt_feeder_vila_nova_de_gaia_2024",
]

stage_structure = {"R32-": 16, "8FNL": 8, "QFNL": 4, "SFNL": 2, "FNL-": 1}


for tournament_key in tournament_keys:

    MATCH_URLS = build_match_urls(
        config,
        tournament_key=tournament_key,
        match_type_key=match_type_key,
        stage_structure=stage_structure,
    )

    all_matches = []

    # Web Scrape
    for url in MATCH_URLS:
        logger.info(f"Scraping {url}")

        scraper = HeadToHeadScraper(url)
        scraper.start_driver()

        try:
            # Extract
            scraper.load_page()
            scraper.wait_for_element(By.CLASS_NAME, "match_inner_stats_mobile")

            match_id, tournament, match_type, tournament_stage = (
                scraper.extract_match_metadata()
            )

            df_long = scraper.extract_head_to_head()

            if df_long is None or df_long.empty:
                logger.warning(f"Skipping match (no data): {url}")
                continue

            df_wide = scraper.to_wide(
                df_long, match_id, tournament, match_type, tournament_stage
            )

            if df_wide is None or df_wide.empty:
                logger.warning(f"Skipping match (wide failed): {url}")
                continue

            # Clean Dataframe
            cleaner = HeadToHeadDataFrameCleaner(df_wide)
            clean_df = cleaner.clean()

            if clean_df is None or clean_df.empty:
                logger.warning(f"Skipping match (clean failed): {url}")
                continue

            # Load Dataframe
            loader = HeadToHeadLoader()
            loader.load(clean_df)

            logger.info(f"Finished match {match_id}")

        except Exception as e:
            logger.error(f"Failed scraping {url}: {e}")

        finally:
            scraper.close()
