# SPDX-License-Identifier: MIT
## @file iot_project.py
# @brief AI from the Ground Up - Chapter 35.
# @author Brian A. Markle
# @date 30 December 2026
# @copyright Copyright (c) 2026 Brian A. Markle. Released under the MIT License (see LICENSE).
# @note Original and author-adapted companion project code.
# @note Developed and adapted for the book with AI assistance.
# @note Project attribution; preserve third-party credits and licenses.
# @note See AUTHORS.md and THIRD_PARTY_NOTICES.md.

"""Synthetic sampling and in-process topic routing with MQTT-style wildcards.

Fictional data only. This is not a real MQTT implementation: there is no
broker, network, session, authentication, TLS, last-will or keep-alive.
QoS and retained messages are simulated in extension_project.py.
"""
import math
from statistics import mean
READINGS=[20.0,21.0,None,23.0,22.0,24.0,25.0,23.0]
## @brief Reject a malformed topic filter before it is used (added 1 January 2027).
#  A wildcard must fill a whole level: "+" anywhere, "#" only as the last level.
#  @param pattern  Topic filter.
#  @throws ValueError for an empty filter, a partial wildcard or a "#" that is not last.
def validate_filter(pattern):
    if not isinstance(pattern,str) or not pattern: raise ValueError("non-empty filter required")
    parts=pattern.split("/")
    for i,part in enumerate(parts):
        if ("+" in part or "#" in part) and part not in ("+","#"):
            raise ValueError("a wildcard must fill a whole level")
        if part=="#" and i!=len(parts)-1: raise ValueError("# must be the final level")
## @brief Reject an empty topic or one containing wildcards (added 1 January 2027).
#  @param topic  Concrete topic name.
#  @throws ValueError if the topic is empty, not a string or contains "+" or "#".
def validate_topic(topic):
    if not isinstance(topic,str) or not topic: raise ValueError("non-empty topic required")
    if "+" in topic or "#" in topic: raise ValueError("topic must not contain wildcards")
## @brief Check whether an MQTT-style topic filter matches a topic.
#  @param pattern  Filter; "+" matches one level, a final "#" matches the rest.
#  @param topic    Concrete topic name (no wildcards).
#  @return True if the filter matches.
#  @throws ValueError for a malformed filter or a wildcard in the topic.
def topic_matches(pattern,topic):
    validate_filter(pattern);validate_topic(topic)
    parts,levels=pattern.split("/"),topic.split("/")
    for i,part in enumerate(parts):
        if part=="#":
            return True
        if i>=len(levels): return False
        if part!="+" and part!=levels[i]: return False
    return len(parts)==len(levels)
## @brief Minimal in-process publish/subscribe router for the demonstration.
class LocalRouter:
    ## @brief Create an empty subscriber table.
    def __init__(self): self.subscribers=[]
    ## @brief Register a callback for a topic filter (wildcards allowed).
    #  @param pattern   Topic filter, e.g. "lab/+/summary" or "lab/#".
    #  @param callback  Function called with each matching message.
    def subscribe(self,pattern,callback):
        validate_filter(pattern)  # refuse a malformed filter before it is stored
        self.subscribers.append((pattern,callback))
    ## @brief Send a copy of a message to every matching subscriber.
    #  @param topic    Concrete topic name.
    #  @param message  Message dict.
    #  @return Number of subscribers the message was delivered to.
    def publish(self,topic,message):
        validate_topic(topic)  # refuse a bad topic before anything is delivered
        delivered=0
        for pattern,callback in self.subscribers:
            if topic_matches(pattern,topic):
                callback(dict(message));delivered+=1
        return delivered
## @brief Summarize readings in fixed windows.
#  @param readings  Sensor readings.
#  @param window    Readings per window.
#  @param period    Seconds between readings.
#  @return List of summary dicts.
#  @throws ValueError unless window and period are positive.
def aggregate(readings,window=4,period=2):
    if type(window) is not int or window<=0: raise ValueError("window must be a positive integer")
    if type(period) not in (int,float) or not math.isfinite(period) or period<=0:
        raise ValueError("period must be a positive finite number")
    result=[]
    for i in range(0,len(readings),window):
        samples=readings[i:i+window]
        # Missing (None), non-numeric, bool and non-finite (NaN/inf) samples are
        # invalid: counted, never averaged, so one bad sample cannot poison a mean.
        valid=[v for v in samples if type(v) in (int,float) and math.isfinite(v)]
        result.append(dict(start_s=i*period, valid=len(valid),
                           invalid=len(samples)-len(valid), expected=len(samples),
                           mean_c=mean(valid) if valid else None))
    return result
## @brief Publish the window summaries and print the received messages.
def main():
    messages=[];router=LocalRouter();router.subscribe("lab/+/summary",messages.append)  # wildcard filter
    for row in aggregate(READINGS): router.publish("lab/sensor/summary",row)
    for m in messages: print(m)
    print("messages:",len(messages),"expected raw samples:",len(READINGS))
if __name__=="__main__":main()
