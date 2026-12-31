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

"""Synthetic sampling and in-process topic routing. Not a real MQTT implementation."""
from statistics import mean
from collections import defaultdict
READINGS=[20.0,21.0,None,23.0,22.0,24.0,25.0,23.0]
## @brief Minimal in-process publish/subscribe router for the demonstration.
class LocalRouter:
    ## @brief Create an empty subscriber table.
    def __init__(self): self.subscribers=defaultdict(list)
    ## @brief Register a callback for a topic.
    #  @param topic     Topic name.
    #  @param callback  Function called with each message.
    def subscribe(self,topic,callback): self.subscribers[topic].append(callback)
    ## @brief Send a copy of a message to every subscriber of a topic.
    #  @param topic    Topic name.
    #  @param message  Message dict.
    def publish(self,topic,message):
        for callback in self.subscribers[topic]: callback(dict(message))
## @brief Summarize readings in fixed windows.
#  @param readings  Sensor readings.
#  @param window    Readings per window.
#  @param period    Seconds between readings.
#  @return List of summary dicts.
#  @throws ValueError unless window and period are positive.
def aggregate(readings,window=4,period=2):
    if window<=0 or period<=0: raise ValueError("positive window and period required")
    result=[]
    for i in range(0,len(readings),window):
        samples=readings[i:i+window]
        valid=[v for v in samples if v is not None]
        result.append(dict(start_s=i*period, valid=len(valid), expected=len(samples),
                           mean_c=mean(valid) if valid else None))
    return result
## @brief Publish the window summaries and print the received messages.
def main():
    messages=[];router=LocalRouter();router.subscribe("lab/sensor/summary",messages.append)
    for row in aggregate(READINGS): router.publish("lab/sensor/summary",row)
    for m in messages: print(m)
    print("messages:",len(messages),"expected raw samples:",len(READINGS))
if __name__=="__main__":main()
