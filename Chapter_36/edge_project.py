# SPDX-License-Identifier: MIT
## @file edge_project.py
# @brief AI from the Ground Up - Chapter 36.
# @author Brian A. Markle
# @date 30 December 2026
# @copyright Copyright (c) 2026 Brian A. Markle. Released under the MIT License (see LICENSE).
# @note Original and author-adapted companion project code.
# @note Developed and adapted for the book with AI assistance.
# @note Project attribution; preserve third-party credits and licenses.
# @note See AUTHORS.md and THIRD_PARTY_NOTICES.md.

"""Scenario calculations, not measurements of a deployed system."""
import math
## @brief Calculate the data volume sent in a period.
#  @param n        Number of devices.
#  @param rate     Messages per second per device.
#  @param payload  Bytes per message.
#  @param seconds  Period in seconds.
#  @return Bytes sent.
#  @throws ValueError if a parameter is negative.
def traffic(n,rate,payload,seconds=3600):
    if any(isinstance(x,bool) or not isinstance(x,(int,float)) or not (isinstance(x,int) or math.isfinite(x)) for x in (n,rate,payload,seconds)) \
            or isinstance(n,float) and not n.is_integer():  # input check added 1 January 2027
        raise ValueError("numeric parameters required")
    if min(n,rate,payload,seconds)<0: raise ValueError("nonnegative parameters required")
    return n*rate*payload*seconds
## @brief Add latency components.
#  @param parts  Latency of each stage in milliseconds.
#  @return Total latency in milliseconds.
#  @throws ValueError if a component is negative.
def latency(parts):
    if not parts: raise ValueError("at least one latency component required")
    if any(isinstance(x,bool) or not isinstance(x,(int,float)) or not (isinstance(x,int) or math.isfinite(x)) for x in parts):
        raise ValueError("finite numeric latencies required")  # input check added 1 January 2027
    if any(x<0 for x in parts): raise ValueError("nonnegative latency required")
    return sum(parts)
## @brief Compare raw and summarized traffic and local and remote latency.
def main():
    raw=traffic(10,20,16)
    summary=traffic(10,1,40)
    local=latency([5,8,2]);remote=latency([5,30,20,30,2])
    print("raw bytes/hour",raw,"summary bytes/hour",summary)
    print("payload reduction %",100*(1-summary/raw))
    print("local ms",local,"remote ms",remote)
    for link in (5,30,100):print("one-way network ms",link,"remote total ms",latency([5,link,20,link,2]))
if __name__=="__main__":main()
