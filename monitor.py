import requests
import time
# Importujemy moduł logging
import logging

# --- Konfiguracja ---
URL_TO_MONITOR = "https://google.com"
DELAY_SECONDS = 5

# --- Konfiguracja Logowania ---
# Ta funkcja konfiguruje, jak mają wyglądać i gdzie mają trafiać nasze logi.
logging.basicConfig(
    level=logging.INFO,  # Określa najniższy poziom logów, które będą wyświetlane (INFO, WARNING, ERROR, etc.)
    format='%(asctime)s - %(levelname)s - %(message)s',  # Definiuje format każdej linijki logu
    handlers=[
        logging.FileHandler("monitor.log"),  # Zapisuje logi do pliku 'monitor.log'
        logging.StreamHandler()  # Wyświetla logi w terminalu (konsoli)
    ]
)

# --- Główna pętla skryptu ---
def main():
    """Główna funkcja, która uruchamia monitoring w nieskończonej pętli."""
    
    # Używamy logging.info zamiast print()
    logging.info("🚀 Rozpoczynam monitorowanie strony %s...", URL_TO_MONITOR)
    
    while True:
        try:
            response = requests.get(URL_TO_MONITOR, timeout=5)

            # response.raise_for_status() to świetna funkcja z biblioteki requests.
            # Automatycznie rzuci wyjątkiem (błędem), jeśli kod statusu to 4xx (błąd klienta) lub 5xx (błąd serwera).
            # Dzięki temu nie musimy ręcznie sprawdzać 'if 200 <= response.status_code < 300'.
            response.raise_for_status()

            # Jeśli linijka powyżej nie rzuciła błędu, to znaczy, że wszystko jest OK.
            logging.info("✅ SUKCES: Strona %s działa poprawnie (Status: %s)", URL_TO_MONITOR, response.status_code)

        # Obsługujemy wyjątki rzucone przez requests (problemy sieciowe lub statusy 4xx/5xx)
        except requests.exceptions.RequestException as e:
            # Używamy logging.error do logowania poważnych błędów
            logging.error("❌ BŁĄD: Nie można połączyć się ze stroną %s. Błąd: %s", URL_TO_MONITOR, e)
        
        # Czekamy przed następnym sprawdzeniem
        time.sleep(DELAY_SECONDS)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        # Obsługujemy eleganckie wyjście ze skryptu po naciśnięciu Ctrl+C
        logging.info("🛑 Monitorowanie zatrzymane przez użytkownika.")