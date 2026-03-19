# the alphavantage api key is stored here to keep it separate from the main trading system code
import dotenv

dotenv.load_dotenv()

ALPHA_VANTAGE_API_KEY = dotenv.getenv("ALPHA_VANTAGE_API_KEY")
