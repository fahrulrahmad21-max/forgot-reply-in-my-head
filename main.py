LINE = "Sorry, I replied in my head so confidently that my brain filed it under 'sent' and moved on with its life."

import os
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
