#for the lecture on exceptions
"""
Problem Set 3: Market Ticker & Yield Parser (parser.py)

Overview:
Continuously prompt a user for a stock trade entry formatted as:
    TICKER SHARES PRICE (e.g., AAPL 10 185.50)
Calculate the total position value and price-per-share yield against a fixed
$4.00 annual dividend, handling malformed inputs without crashing.

Specification:
1. Input Loop:
   - Prompt the user with "Trade: " inside an infinite loop (while True).
   - Expect three space-separated tokens: a ticker symbol (letters only),
     an integer share count, and a floating-point share price.
   - Catch EOFError (Ctrl+D on macOS/Linux, Ctrl+Z on Windows), print a
     newline, and exit cleanly (break).

2. Validation & Exception Handling:
   - Token Count (ValueError): If input does not unpack into 3 values, reprompt.
   - Ticker Validation: Ensure ticker contains only alphabetic characters
     (isalpha()). If not, manually raise ValueError and reprompt.
   - Numeric Parsing (ValueError): Convert shares to int and price to float.
     If conversion fails, reprompt.
   - Zero/Negative Constraints (ZeroDivisionError & ValueError):
     * Annual dividend = $4.00 per share.
     * Dividend yield (%) = (4.00 / price) * 100.
     * If price is 0, catch ZeroDivisionError and reprompt.
     * If shares <= 0 or price < 0, raise ValueError and reprompt.

3. Output:
   - Normalize ticker to uppercase.
   - Print total position value (shares * price) to 2 decimal places with a
     dollar sign, followed by dividend yield to 2 decimal places with a
     percent sign, then exit the loop.
   - Exact format: TICKER: $X,XXX.XX (Yield: Y.YY%)

Example Runs:
    $ python parser.py
    Trade: AAPL 10
    Trade: 1234 10 150.00
    Trade: AAPL ten 150.00
    Trade: AAPL 10 0
    Trade: AAPL -5 150.00
    Trade: aapl 10 200.00
    AAPL: $2,000.00 (Yield: 2.00%)

    $ python parser.py
    Trade: msft 25 400
    MSFT: $10,000.00 (Yield: 1.00%)
"""

def main():
    parser()

def parser():    
    while True:
        try:  
            ticker, shares, price = input("Please input your trade as tickers, shares, and price.\nFor example: AAPL 10 200.51\n").split()
            shares = int(shares)
            price = float(price)
            if not ticker.isalpha():
                raise ValueError
            elif price < 0 or shares <= 0:
                raise ValueError
            div_yield = (4 / price) * 100
        except ZeroDivisionError:
            print("Invalid price. Reenter\n")
        except EOFError:
            print("\nInput ended.")
            return
        except ValueError: 
            print("Invalid trade. Reenter.\n")
        else:
            print(f"{ticker.upper()}: ${shares * price:,.2f} (Yield: {div_yield:.2f}%)")
            break
        
main()