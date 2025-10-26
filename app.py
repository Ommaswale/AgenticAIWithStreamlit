import logging
from src.App.LoadApp import LoadApp

logging.basicConfig(
    level=logging.DEBUG,
    format="%(asctime)s - %(levelname)s - %(name)s - %(message)s",
    filename="workflow.log",
    filemode="w"
)

logger = logging.getLogger(__name__)

if __name__ == "__main__":
    logger.info("Starting application")
    LoadApp().load_app()