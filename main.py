import os
import requests
from dotenv import load_dotenv
load_dotenv()
from google import genai
from google.genai import types

AVAILABLE_SYMBOLS = [
    "bitcoin",
    "ethereum",
    "tether",
    "solana",
    "dogecoin"
]

AVAILABLE_CURRENCIES = [
    "usd",
    "eur",
    "gbp"
]

current_model = "gemini-3.1-flash-lite"
temperature = 0.0
max_output_tokens = 1024

def initialize_client():
    if not os.getenv("GEMINI_API_KEY"):
        print("\nSystem Error: Gemini API key not found. Please check your .env file\n")
        exit(1)
    return genai.Client()

def get_prices(symbols, currency):
    new_symbols = ",".join(symbols)
    url = f"https://api.coingecko.com/api/v3/simple/price?ids={new_symbols}&vs_currencies={currency}"
    try:
        
        response = requests.get(url, timeout = 10)
        if response.status_code != 200:
            return (None, f"\nSystem Error: API returned error code {response.status_code}\n")
        data = response.json()
        prices = {}
        for symbol in symbols:
            price = data[symbol][currency]
            prices[symbol] = price
        return (prices, None)
        

    except requests.exceptions.RequestException as e:
        return(None, f"\nNetwork or Request Error: {e}\n")
    
    except KeyError:
        return (None, "\nUnexpected response format: could not find the price in the response.\n")

def get_commentary(prices_dict, client, selected_currency):
    contents = "I will be providing you with symbols and their prices. "
    contents_end = "I want you to analyze the given data and give me a two-sentence summary on market trends."

    for symbol in prices_dict:
        contents+= f"{symbol.capitalize()} with a price of {prices_dict[symbol]} {selected_currency.upper()}. "
    contents+= contents_end

    try:
        config = types.GenerateContentConfig(
            temperature = temperature,
            max_output_tokens = max_output_tokens,
        )

        response_stream = client.models.generate_content_stream(
            model = current_model,
            contents = contents,
            config = config
        )
        full_response=""
        for chunk in response_stream:
            if chunk.text:
                full_response += chunk.text

        if full_response:
            return("\nGemini: " + full_response, None)
        else:
            return("\nGemini: No response returned", None)

    except Exception as e:
        return (None, f"\nAPI Error: {e}")


def show_currencies():
    print(f"\n----- CURRENCY LIST -----")
    for idx, currency in enumerate(AVAILABLE_CURRENCIES, start = 1):
        print(f"    {idx}       {currency}")
    print(f"-------------------------\n")

def show_symbols():
    print(f"\n----- SYMBOL LIST -----")
    for idx, symbol in enumerate(AVAILABLE_SYMBOLS, start = 1):
        print(f"    {idx}       {symbol}")
    print(f"-----------------------\n")




def main():
    """This is the main function responsible for configuration and logic of the code."""
    client = initialize_client()

    print("\nWelcome to the Crypto AI CLI! Follow the instructions to compare cryptocurrency prices or press 'q' to quit.")

    while True:
        print("\nPlease enter the number(s) of the symbol(s) you want (e.g., 2 4)")
        show_symbols()
        symbol_input= input("You: ")
        clean_sym_input = symbol_input.strip().split()
        if not clean_sym_input:
            print("\nNothing entered; please select at least one number.")
            continue
        if clean_sym_input[0].lower() == "q":
            print("\nGoodbye!\n")
            break
        selected_symbols = []
        symbol_error = False

        for num_str in clean_sym_input:
            if not num_str.isnumeric():
                symbol_error = True
                break
            idx = int(num_str)
            if idx > len(AVAILABLE_SYMBOLS) or idx < 1:
                symbol_error = True
                break
            selected_symbols.append(AVAILABLE_SYMBOLS[idx-1])

        if symbol_error:
            print("\nPlease enter a valid value for the symbol(s) you want (e.g., 3)")
            continue
        selected_symbols_U = []
        for item in selected_symbols:
            selected_symbols_U.append(item.capitalize())
        print(f"\nSelected Symbols: {', '.join(selected_symbols_U)}\n")
        
        print("Please enter the number of the currency you want (e.g., 2)")
        show_currencies()
        curr_input = input("You: ")
        clean_curr_input = curr_input.strip().split()
        if not clean_curr_input:
            print("\nPlease enter a single value for the currency you want (e.g., 2)")
            continue
        if clean_curr_input[0].lower() == "q":
            print("\nGoodbye!\n")
            break
        
        if not clean_curr_input[0].isnumeric():
            print("\nPlease enter a valid number of the currency you want (e.g., 2)")
            continue
        else:
            int_curr_input = int(clean_curr_input[0])
            if int_curr_input > len(AVAILABLE_CURRENCIES) or int_curr_input <1:
                print("\nPlease enter a valid number of the currency you want (e.g., 2)")
                continue
            else:
                selected_currency = AVAILABLE_CURRENCIES[int_curr_input-1]
                print(f"\nSelected Currency: {selected_currency.upper()}")

        prices, error_comment = get_prices(selected_symbols, selected_currency)
        
        if error_comment:
            print(f"\nNo price found. {error_comment}")
            continue
        
        else:
            print("\n----- Today's prices -----")
            for item in prices:
                print(f"  {item} : {prices[item]} {selected_currency.upper()}")
            print("--------------------------\n")

        comment_prices, comment_error = get_commentary(prices, client, selected_currency)
        if comment_error:
            print(comment_error)
        
        else:
            print(comment_prices)



if __name__ == "__main__":
    main()