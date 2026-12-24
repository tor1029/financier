#Unit Tests Leture Short #1/1 - pytest
def main():
  while True:
    au = input("AU: ")
    try:
      au = float(au)
      break
    except ValueError:
      continue

  print(f"{au} AU is {convert(au)} m")

def convert(au):
  if not isinstance(au, (int, float)):
    raise TypeError("ai mist be an int or float")
  return au * 149597870700

if __name__ == "__main__":
    main()