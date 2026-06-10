# Crypto AI Pulse

A small command-line tool that fetches live cryptocurrency prices from
[CoinGecko](https://www.coingecko.com/) and asks Google's Gemini model for a
two-sentence summary of the current market trend.

## Features

- Live prices via the public CoinGecko `simple/price` API (no key required).
- AI-generated, two-sentence market commentary using the Gemini API
  (`gemini-3.1-flash-lite`, streamed).
- Interactive CLI — pick one or more symbols and a fiat currency by number.
- Supported symbols: `bitcoin`, `ethereum`, `tether`, `solana`, `dogecoin`.
- Supported currencies: `usd`, `eur`, `gbp`.

## Requirements

- Python 3.9+
- A Gemini API key ([Google AI Studio](https://aistudio.google.com/apikey))

## Setup

```bash
# 1. Clone the repository
git clone https://github.com/madebyibrahim/crypto-ai-pulse.git
cd crypto-ai-pulse

# 2. (Recommended) Create and activate a virtual environment
python -m venv venv
source venv/bin/activate          # On Windows: venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Create your .env file from the template and add your key
cp .env.example .env
# then edit .env and set GEMINI_API_KEY=your_real_key
```

Your `.env` should look like:

```
GEMINI_API_KEY=your_key_here
```

## Usage

Run the script from the project root:

```bash
python main.py
```

You will be prompted to:

1. Enter the number(s) of the symbol(s) you want (e.g., `2 4` for multiple).
2. Enter the number of the currency you want (e.g., `1` for USD).

Enter `q` at any prompt to quit.

## Sample Output

```
Welcome to the Crypto AI CLI! Follow the instructions to compare cryptocurrency prices or press 'q' to quit.

Please enter the number(s) of the symbol(s) you want (e.g., 2 4)

----- SYMBOL LIST -----
    1       bitcoin
    2       ethereum
    3       tether
    4       solana
    5       dogecoin
-----------------------

You: 1 2

Selected Symbols: Bitcoin, Ethereum

Please enter the number of the currency you want (e.g., 2)

----- CURRENCY LIST -----
    1       usd
    2       eur
    3       gbp
-------------------------

You: 1

Selected Currency: USD

----- Today's prices -----
  bitcoin : 67432 USD
  ethereum : 3521 USD
--------------------------

Gemini: Bitcoin and Ethereum are both trading at strong levels, suggesting continued bullish momentum in the major crypto market. Investors appear confident, with prices reflecting sustained demand for the top two cryptocurrencies.
```

## Project Structure

```
crypto-ai-pulse/
├── main.py            # CLI entry point
├── requirements.txt   # Python dependencies
├── .env.example       # Template for your .env file
├── .gitignore
└── README.md
```

## License

This project is licensed under the MIT License — see the [LICENSE.md](LICENSE.md) file for details.
