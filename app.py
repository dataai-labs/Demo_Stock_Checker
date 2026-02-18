from flask import Flask, render_template, request, jsonify
from stock_data import get_countries, search_tickers, get_stock_details, get_stock_history

app = Flask(__name__)


@app.route("/")
def index():
    countries = get_countries()
    return render_template("index.html", countries=countries)


@app.route("/api/search")
def api_search():
    country = request.args.get("country", "US")
    query = request.args.get("q", "")
    results = search_tickers(country, query)
    return jsonify(results)


@app.route("/stock/<country>/<ticker>")
def stock_detail(country, ticker):
    details = get_stock_details(country, ticker)
    if not details:
        return render_template("error.html", message=f"Could not fetch data for {ticker}"), 404
    countries = get_countries()
    return render_template("stock_detail.html", stock=details, country=country, countries=countries)


@app.route("/api/history/<country>/<ticker>")
def api_history(country, ticker):
    period = request.args.get("period", "1mo")
    valid_periods = ["5d", "1mo", "3mo", "6mo", "1y", "2y", "5y"]
    if period not in valid_periods:
        period = "1mo"
    data = get_stock_history(country, ticker, period)
    if not data:
        return jsonify({"error": "No data available"}), 404
    return jsonify(data)


if __name__ == "__main__":
    app.run(debug=True, port=5001)
