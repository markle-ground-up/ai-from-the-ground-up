# SPDX-License-Identifier: MIT
## @file generate_dirty_data.py
# @brief AI from the Ground Up - Chapter 8.
# @author Brian A. Markle
# @date 30 December 2026
# @copyright Copyright (c) 2026 Brian A. Markle. Released under the MIT License (see LICENSE).
# @note Original and author-adapted companion project code.
# @note Developed and adapted for the book with AI assistance.
# @note Project attribution; preserve third-party credits and licenses.
# @note See AUTHORS.md and THIRD_PARTY_NOTICES.md.

"""Make a deterministic corrupted teaching copy of the Chapter 6 data."""
from pathlib import Path
import pandas as pd
HERE=Path(__file__).resolve().parent

## @brief Create the dirty dataset by inserting missing, invalid, duplicate and conflicting values.
#  @return DataFrame of strings with the planted problems.
def generate():
    d=pd.read_csv(HERE/"pristine_motor_readings.csv",dtype=str,keep_default_na=False)
    changes={2:("load_percent",""),3:("load_percent","bad"),
             4:("load_percent","110"),5:("observed_temp_c",""),
             6:("observed_temp_c","1000"),8:("motor_id"," a "),
             9:("observed_temp_c","inf"),10:("motor_id","Z")}
    for i,(col,value) in changes.items():
        d.loc[d["reading_id"]==str(i),col]=value
    duplicate=d.loc[d["reading_id"]=="1"].copy()
    conflict=d.loc[d["reading_id"]=="7"].copy()
    conflict["observed_temp_c"]="88"
    return pd.concat([d,duplicate,conflict],ignore_index=True)

if __name__=="__main__":
    generate().to_csv(HERE/"dirty_motor_readings.csv",index=False)
