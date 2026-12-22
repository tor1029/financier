#just the second part, simply creating my own library...
import sys

from libraries import goodbye

if len(sys.argv) == 2:
    goodbye(sys.argv[1])