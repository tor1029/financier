#This pertains to the lecture on Unit Tests - Harvard CS50 Intro to Python
import sys

def main():
    while True:
        prompt = input("Please input in the following format:\nTICKER,SHARES,BUY_PRICE,CURRENT_PRICE\n")
        try:
            formatted = parse_holdings(prompt)
            break
        except ValueError as e:
            print(e)
    p_l = calculate_returns(formatted)
    print(f"Your total % P/L is: {pct_pl:.2f}%.")
    pct_pl = calculate_pct_returns(p_l, formatted)
    result = classify_position(pct_pl)
    print(result)

def parse_holdings(prompt):

    items = [item.strip() for item in prompt.split(",")]
    if len(items) != 4:
        raise ValueError("Please input the correct amount of variables.\n")
    ticker, shares, buy_price, current_price = items
    try:
        formatted = (str(ticker.upper()), int(shares), float(buy_price), float(current_price))
    except ValueError:
        raise ValueError("Shares, Buy Price, and Current Price must be valid numbers.\n")
    if not 1 <= len(formatted[0]) < 6 or not formatted[0].isalpha():
        raise ValueError("Please input a valid ticker.\n")
    if not formatted[1] > 0:
        raise ValueError("Please input a valid share count.\n")
    if not formatted[2] > 0:
        raise ValueError("Please input a valid buy price.\n")
    if not formatted[3] > 0:
        raise ValueError("Please input a valid current price.\n")
    return formatted

def calculate_returns(formatted):
    p_l = ((formatted[3] - formatted[2]) * formatted[1])
    print(f"Your total $ P/L is: {p_l:.2f}.")
    return p_l

def calculate_pct_returns(p_l, formatted):
    pct_pl = (p_l / (formatted[2] * formatted[1])) * 100
    return pct_pl

def classify_position(pct_pl):
    if pct_pl <= -15:
        result = "STRONG LOSS"
    elif pct_pl < 0:
        result = "LOSS"
    elif pct_pl == 0:
        result = "BREAK EVEN"
    elif pct_pl < 15:
        result = "GAIN"
    else:
        result = "STRONG GAIN"
    return result

if __name__ == "__main__":
    main()