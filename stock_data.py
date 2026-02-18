import yfinance as yf
from datetime import datetime, timedelta

# Country -> (Exchange suffix, Display name)
COUNTRIES = {
    "US": {"name": "United States", "suffix": "", "currency": "USD"},
    "IN": {"name": "India (NSE)", "suffix": ".NS", "currency": "INR"},
    "IN_BSE": {"name": "India (BSE)", "suffix": ".BO", "currency": "INR"},
    "UK": {"name": "United Kingdom", "suffix": ".L", "currency": "GBP"},
    "JP": {"name": "Japan", "suffix": ".T", "currency": "JPY"},
    "DE": {"name": "Germany", "suffix": ".DE", "currency": "EUR"},
    "HK": {"name": "Hong Kong", "suffix": ".HK", "currency": "HKD"},
    "AU": {"name": "Australia", "suffix": ".AX", "currency": "AUD"},
    "CA": {"name": "Canada", "suffix": ".TO", "currency": "CAD"},
    "FR": {"name": "France", "suffix": ".PA", "currency": "EUR"},
    "KR": {"name": "South Korea", "suffix": ".KS", "currency": "KRW"},
    "SG": {"name": "Singapore", "suffix": ".SI", "currency": "SGD"},
    "BR": {"name": "Brazil", "suffix": ".SA", "currency": "BRL"},
    "CN": {"name": "China (Shanghai)", "suffix": ".SS", "currency": "CNY"},
}

# Curated popular tickers per country (ticker without suffix -> company name)
TICKERS = {
    "US": {
        "AAPL": "Apple Inc.",
        "MSFT": "Microsoft Corporation",
        "GOOGL": "Alphabet Inc.",
        "AMZN": "Amazon.com Inc.",
        "META": "Meta Platforms Inc.",
        "TSLA": "Tesla Inc.",
        "NVDA": "NVIDIA Corporation",
        "JPM": "JPMorgan Chase & Co.",
        "V": "Visa Inc.",
        "JNJ": "Johnson & Johnson",
        "WMT": "Walmart Inc.",
        "PG": "Procter & Gamble Co.",
        "UNH": "UnitedHealth Group Inc.",
        "HD": "The Home Depot Inc.",
        "MA": "Mastercard Inc.",
        "DIS": "The Walt Disney Company",
        "NFLX": "Netflix Inc.",
        "ADBE": "Adobe Inc.",
        "CRM": "Salesforce Inc.",
        "INTC": "Intel Corporation",
        "AMD": "Advanced Micro Devices Inc.",
        "PYPL": "PayPal Holdings Inc.",
        "BA": "Boeing Company",
        "CSCO": "Cisco Systems Inc.",
        "PEP": "PepsiCo Inc.",
        "KO": "The Coca-Cola Company",
        "COST": "Costco Wholesale Corp.",
        "ABBV": "AbbVie Inc.",
        "MRK": "Merck & Co. Inc.",
        "XOM": "Exxon Mobil Corporation",
    },
    "IN": {
        "RELIANCE": "Reliance Industries Ltd.",
        "TCS": "Tata Consultancy Services",
        "INFY": "Infosys Ltd.",
        "HDFCBANK": "HDFC Bank Ltd.",
        "ICICIBANK": "ICICI Bank Ltd.",
        "HINDUNILVR": "Hindustan Unilever Ltd.",
        "SBIN": "State Bank of India",
        "BHARTIARTL": "Bharti Airtel Ltd.",
        "ITC": "ITC Ltd.",
        "KOTAKBANK": "Kotak Mahindra Bank Ltd.",
        "LT": "Larsen & Toubro Ltd.",
        "AXISBANK": "Axis Bank Ltd.",
        "WIPRO": "Wipro Ltd.",
        "HCLTECH": "HCL Technologies Ltd.",
        "MARUTI": "Maruti Suzuki India Ltd.",
        "SUNPHARMA": "Sun Pharmaceutical Industries",
        "TATAMOTORS": "Tata Motors Ltd.",
        "TATASTEEL": "Tata Steel Ltd.",
        "POWERGRID": "Power Grid Corporation",
        "NTPC": "NTPC Ltd.",
    },
    "IN_BSE": {
        "500325": "Reliance Industries Ltd.",
        "532540": "Tata Consultancy Services",
        "500209": "Infosys Ltd.",
        "500180": "HDFC Bank Ltd.",
        "532174": "ICICI Bank Ltd.",
    },
    "UK": {
        "SHEL": "Shell plc",
        "AZN": "AstraZeneca plc",
        "HSBA": "HSBC Holdings plc",
        "ULVR": "Unilever plc",
        "BP": "BP plc",
        "GSK": "GSK plc",
        "RIO": "Rio Tinto plc",
        "DGE": "Diageo plc",
        "BATS": "British American Tobacco",
        "LSEG": "London Stock Exchange Group",
        "VOD": "Vodafone Group plc",
        "BARC": "Barclays plc",
        "LLOY": "Lloyds Banking Group",
    },
    "JP": {
        "7203": "Toyota Motor Corp.",
        "6758": "Sony Group Corp.",
        "9984": "SoftBank Group Corp.",
        "6861": "Keyence Corp.",
        "8306": "Mitsubishi UFJ Financial",
        "6902": "DENSO Corp.",
        "9432": "Nippon Telegraph & Telephone",
        "6501": "Hitachi Ltd.",
        "7741": "HOYA Corp.",
        "4063": "Shin-Etsu Chemical Co.",
        "8035": "Tokyo Electron Ltd.",
        "7267": "Honda Motor Co.",
        "6098": "Recruit Holdings Co.",
    },
    "DE": {
        "SAP": "SAP SE",
        "SIE": "Siemens AG",
        "ALV": "Allianz SE",
        "DTE": "Deutsche Telekom AG",
        "BAS": "BASF SE",
        "MBG": "Mercedes-Benz Group AG",
        "BMW": "Bayerische Motoren Werke AG",
        "MUV2": "Munich Re",
        "VOW3": "Volkswagen AG",
        "ADS": "Adidas AG",
        "DB1": "Deutsche Boerse AG",
        "IFX": "Infineon Technologies AG",
    },
    "HK": {
        "0700": "Tencent Holdings Ltd.",
        "9988": "Alibaba Group Holding",
        "0005": "HSBC Holdings plc",
        "0941": "China Mobile Ltd.",
        "1299": "AIA Group Ltd.",
        "0388": "Hong Kong Exchanges",
        "2318": "Ping An Insurance",
        "0883": "CNOOC Ltd.",
        "1398": "ICBC",
        "3690": "Meituan",
        "9618": "JD.com Inc.",
        "9888": "Baidu Inc.",
    },
    "AU": {
        "BHP": "BHP Group Ltd.",
        "CBA": "Commonwealth Bank",
        "CSL": "CSL Ltd.",
        "NAB": "National Australia Bank",
        "WBC": "Westpac Banking Corp.",
        "ANZ": "ANZ Group Holdings",
        "WES": "Wesfarmers Ltd.",
        "MQG": "Macquarie Group Ltd.",
        "FMG": "Fortescue Metals Group",
        "WOW": "Woolworths Group Ltd.",
        "RIO": "Rio Tinto Ltd.",
        "TLS": "Telstra Group Ltd.",
    },
    "CA": {
        "RY": "Royal Bank of Canada",
        "TD": "Toronto-Dominion Bank",
        "SHOP": "Shopify Inc.",
        "ENB": "Enbridge Inc.",
        "BN": "Brookfield Corp.",
        "CNR": "Canadian National Railway",
        "BMO": "Bank of Montreal",
        "CP": "Canadian Pacific Kansas City",
        "BNS": "Bank of Nova Scotia",
        "SU": "Suncor Energy Inc.",
        "ATD": "Alimentation Couche-Tard",
        "MFC": "Manulife Financial Corp.",
    },
    "FR": {
        "MC": "LVMH Moët Hennessy",
        "OR": "L'Oréal S.A.",
        "TTE": "TotalEnergies SE",
        "SAN": "Sanofi S.A.",
        "AIR": "Airbus SE",
        "SU": "Schneider Electric SE",
        "BNP": "BNP Paribas S.A.",
        "AI": "Air Liquide S.A.",
        "CS": "AXA S.A.",
        "DG": "Vinci S.A.",
        "RI": "Pernod Ricard S.A.",
        "KER": "Kering S.A.",
    },
    "KR": {
        "005930": "Samsung Electronics",
        "000660": "SK Hynix Inc.",
        "373220": "LG Energy Solution",
        "207940": "Samsung Biologics",
        "005380": "Hyundai Motor Co.",
        "006400": "Samsung SDI Co.",
        "035420": "NAVER Corp.",
        "035720": "Kakao Corp.",
        "051910": "LG Chem Ltd.",
        "068270": "Celltrion Inc.",
    },
    "SG": {
        "D05": "DBS Group Holdings",
        "O39": "Oversea-Chinese Banking",
        "U11": "United Overseas Bank",
        "Z74": "Singapore Telecommunications",
        "BN4": "Keppel Corp. Ltd.",
        "C6L": "Singapore Airlines",
        "A17U": "CapitaLand Ascendas REIT",
        "C38U": "CapitaLand Integrated",
        "Y92": "Thai Beverage PCL",
    },
    "BR": {
        "PETR4": "Petrobras",
        "VALE3": "Vale S.A.",
        "ITUB4": "Itaú Unibanco",
        "BBDC4": "Bradesco",
        "ABEV3": "Ambev S.A.",
        "WEGE3": "WEG S.A.",
        "RENT3": "Localiza Rent a Car",
        "BBAS3": "Banco do Brasil",
        "SUZB3": "Suzano S.A.",
        "JBSS3": "JBS S.A.",
    },
    "CN": {
        "600519": "Kweichow Moutai",
        "601318": "Ping An Insurance",
        "600036": "China Merchants Bank",
        "601899": "Zijin Mining Group",
        "600900": "China Yangtze Power",
        "601012": "LONGi Green Energy",
        "600276": "Jiangsu Hengrui Medicine",
        "600030": "CITIC Securities",
        "601166": "Industrial Bank Co.",
        "600809": "Shanxi Xinghuacun Fen Wine",
    },
}


def get_countries():
    """Return list of countries with their codes."""
    return [{"code": code, "name": info["name"]} for code, info in COUNTRIES.items()]


def search_tickers(country_code, query):
    """Search tickers by partial name or ticker symbol."""
    if country_code not in TICKERS:
        return []

    query = query.strip().upper()
    if not query:
        # Return all tickers for the country
        return [
            {"ticker": ticker, "name": name}
            for ticker, name in TICKERS[country_code].items()
        ]

    results = []
    for ticker, name in TICKERS[country_code].items():
        if query in ticker.upper() or query in name.upper():
            results.append({"ticker": ticker, "name": name})

    return results


def get_full_ticker(country_code, ticker):
    """Get the full ticker symbol with exchange suffix."""
    suffix = COUNTRIES.get(country_code, {}).get("suffix", "")
    return f"{ticker}{suffix}"


def get_stock_details(country_code, ticker):
    """Fetch stock details from yfinance."""
    full_ticker = get_full_ticker(country_code, ticker)
    try:
        stock = yf.Ticker(full_ticker)
        info = stock.info

        if not info or info.get("trailingPegRatio") is None and info.get("regularMarketPrice") is None:
            # Try to get at least basic data from history
            hist = stock.history(period="5d")
            if hist.empty:
                return None

        currency = COUNTRIES.get(country_code, {}).get("currency", "USD")
        company_name = TICKERS.get(country_code, {}).get(ticker, info.get("longName", ticker))

        details = {
            "ticker": ticker,
            "full_ticker": full_ticker,
            "name": company_name,
            "long_name": info.get("longName", company_name),
            "currency": info.get("currency", currency),
            "price": info.get("regularMarketPrice") or info.get("currentPrice"),
            "previous_close": info.get("regularMarketPreviousClose") or info.get("previousClose"),
            "open": info.get("regularMarketOpen") or info.get("open"),
            "day_high": info.get("regularMarketDayHigh") or info.get("dayHigh"),
            "day_low": info.get("regularMarketDayLow") or info.get("dayLow"),
            "volume": info.get("regularMarketVolume") or info.get("volume"),
            "market_cap": info.get("marketCap"),
            "fifty_two_week_high": info.get("fiftyTwoWeekHigh"),
            "fifty_two_week_low": info.get("fiftyTwoWeekLow"),
            "pe_ratio": info.get("trailingPE"),
            "eps": info.get("trailingEps"),
            "dividend_yield": info.get("dividendYield"),
            "sector": info.get("sector"),
            "industry": info.get("industry"),
            "country": COUNTRIES.get(country_code, {}).get("name", ""),
            "exchange": info.get("exchange", ""),
        }

        # Calculate change
        if details["price"] and details["previous_close"]:
            details["change"] = round(details["price"] - details["previous_close"], 2)
            details["change_percent"] = round(
                (details["change"] / details["previous_close"]) * 100, 2
            )
        else:
            details["change"] = None
            details["change_percent"] = None

        return details

    except Exception as e:
        print(f"Error fetching stock data for {full_ticker}: {e}")
        return None


def get_stock_history(country_code, ticker, period="1mo"):
    """Fetch stock price history for charting."""
    full_ticker = get_full_ticker(country_code, ticker)
    try:
        stock = yf.Ticker(full_ticker)
        hist = stock.history(period=period)

        if hist.empty:
            return None

        data = {
            "dates": [d.strftime("%Y-%m-%d") for d in hist.index],
            "prices": [round(p, 2) for p in hist["Close"].tolist()],
            "volumes": hist["Volume"].tolist(),
        }
        return data

    except Exception as e:
        print(f"Error fetching history for {full_ticker}: {e}")
        return None
