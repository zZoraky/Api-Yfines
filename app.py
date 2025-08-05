from flask import Flask, jsonify, request
import yfinance as yf
import certifi
import os

os.environ['CURL_CA_BUNDLE'] = certifi.where()
app = Flask(__name__)

@app.route('/stocks/<tickers>', methods=['GET'])
def get_multiple_stocks(tickers):
    tickers_list = tickers.split(',')
    result = {}

    for ticker in tickers_list:
        symbol = ticker.upper() + '.SA'
        stock = yf.Ticker(symbol)
        info = stock.info
        if not info:
            result[ticker.upper()] = {"error": "Ticker não encontrado"}
            continue

        keys_to_return = [
            "currentPrice",
            "previousClose",
            "open",
            "dayLow",
            "dayHigh",
            "volume",
            "marketCap",
            "trailingPE",
            "forwardPE",
            "dividendYield",
            "beta",
            "shortName",
            "longBusinessSummary",
        ]

        filtered_info = {k: info.get(k) for k in keys_to_return if k in info}
        result[ticker.upper()] = filtered_info

    return jsonify(result)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)