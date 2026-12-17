import time
from datetime import date

seconds = time.time()
today = date.today()

print(f"Seconds since January 1, 1970: {seconds:,.4f} or {seconds:.2e} "
      f"in scientific notation")
print(today.strftime("%b %d %Y"))
