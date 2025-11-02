from src.data_loaders import AnimaeDataLoader
from src.vector_store import VectorStoreBuilder
from dotenv import load_dotenv
from utils.logger import get_logger
from utils.custom_exception import CustomException

load_dotenv()

logger = get_logger(__name__)

def main():
    try:
        logger.info("Start pipeline...")

        loader = AnimaeDataLoader("data/anime_with_synopsis.csv" , "data/anime_updated.csv")
        processed_csv = loader.load_and_process()

        logger.info("data loaded and processed")

        vector_builder = VectorStoreBuilder(csv_path=processed_csv)

        vector_builder.build_and_save_vectorstore()

        logger.info("Vector store build sucessfully...")

        logger.info("Pipeline built sucessfully....")
    
    except Exception as e:

        logger.error(f"Failed to execute pipeline {str(e)}")

        raise CustomException("Error during pipeline intialization" , e)
    
if __name__=="__main__":
     main()