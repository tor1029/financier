"""
Unit Tests for Portfolio Analyzer & Risk Check
CS50P - Unit Tests Project

OBJECTIVE:
    Write pytest unit tests verifying every non-main() function in portfolio.py,
    covering normal behavior, normalization, boundary values, rounding, and
    expected ValueError exceptions.

HOW TO RUN:
    pytest test_portfolio.py
"""

import pytest
from portfolio import (
    parse_holdings,
    calculate_returns,
    calculate_pct_returns,
    classify_position,
)

def test_parse_holdings_valid():
    assert parse_holdings("AAPL, 10, 150.0, 160.0") == ("AAPL", 10, 150.0, 160.0) #testing general format conversion
    assert parse_holdings("aApl, 10  , 150.0 , 160.0  ") == ("AAPL", 10, 150.0, 160.0) #testing whitespace striping and capitalizing,
    assert parse_holdings("aApl, 10  , 150  , 160  ") == ("AAPL", 10, 150.0, 160.0) #testing ints -> floats (prices)
    assert parse_holdings("A, 10, 150.0, 160.0") == ("A", 10, 150.0, 160.0) #testing 1 length ticker works
    assert parse_holdings("AAPLL, 10, 150.0, 160.0") == ("AAPLL", 10, 150.0, 160.0) #testing 5 length ticker works

def test_parse_holdings_invalid():
    with pytest.raises(ValueError, match="Shares, Buy Price, and Current Price must be valid numbers.\n"):#checking the raising if share is not an int
        parse_holdings("AAPL, wrong, 10.0, 10.0")
    with pytest.raises(ValueError, match="Shares, Buy Price, and Current Price must be valid numbers.\n"):#checking the raising is buy price is not a number
        parse_holdings("AAPL, 10, wrong, 10.0")
    with pytest.raises(ValueError, match="Shares, Buy Price, and Current Price must be valid numbers.\n"):#checking the raising if current price is not a number
        parse_holdings("AAPL, 10, 10.0, wrong")
    with pytest.raises(ValueError, match="Please input a valid ticker.\n"):#checking if a number in the ticker place is raised correctly
        parse_holdings("1, 10, 10.0 , 10.0")
    with pytest.raises(ValueError, match="Please input a valid ticker.\n"):#checking if a wrongly long ticker name is raised correctly (max is 5)
        parse_holdings("AAPLAA, 10, 10.0 , 10.0")
    with pytest.raises(ValueError, match="Please input a valid share count.\n"): #check if 0 is rightfully raised in the share count
        parse_holdings("AAPL, 0, 10.0, 10.0")
    with pytest.raises(ValueError, match="Please input a valid share count.\n"): #check if a negative is rightfully raised in the share count
        parse_holdings("AAPL, -1, 10.0, 10.0")
    with pytest.raises(ValueError, match="Please input a valid buy price.\n"): #check if a 0 is rightfully raised in the buy price
        parse_holdings("AAPL, 10, 0.0, 10.0")
    with pytest.raises(ValueError, match="Please input a valid buy price.\n"): #check if a negative is rightfully raised in the buy price
        parse_holdings("AAPL, 10, -1.0, 10.0")
    with pytest.raises(ValueError, match="Please input a valid current price.\n"): #check if a 0 is rightfully raised in the current price
        parse_holdings("AAPL, 10, 10.0, 0.0")
    with pytest.raises(ValueError, match="Please input a valid current price.\n"): #check if a negative is rightfully raised in the current price
        parse_holdings("AAPL, 10, 10.0, -1.0")

def test_calculate_returns():
    assert calculate_returns(("AAPL", 1, 10.0, 10.0)) == 0.0 #testing break even
    assert calculate_returns(("AAPL", 1, 10.0, 11.0)) == 1.0 #testing profit
    assert calculate_returns(("AAPL", 1, 10.0, 9.0)) == -1.0 #testing loss

def test_calculate_pct_returns():
    assert calculate_pct_returns(0.0, ("AAPL", 1, 10.0, 10.0)) == 0.0 #testing break even
    assert calculate_pct_returns(1.0, ("AAPL", 1, 10.0, 11.0)) == 10.0 #testing profit
    assert calculate_pct_returns(-1.0, ("AAPL", 1, 10.0, 9.0)) == -10.0 #testing loss

def test_classify_position():
    assert classify_position(0.0) == "BREAK EVEN"
    assert classify_position(-15.0) == "STRONG LOSS"
    assert classify_position(-16.0) == "STRONG LOSS"
    assert classify_position(-14.0) == "LOSS"
    assert classify_position(14.0) == "GAIN"
    assert classify_position(15.0) == "STRONG GAIN"
    assert classify_position(16.0) == "STRONG GAIN"