# 649. Dota2 Senate   Medium   Queue

Accepted code (language: Python 3)

```python
from collections import deque

class Solution(object):

    def predictPartyVictory(self, senate):

        """
        :type senate: str
        :rtype: str
        """

        dc={}

        for i in senate:

            if i not in dc:

                dc[i]=0

            dc[i]+=1

        if len(dc)==1:

            if "R" in dc:

                return  "Radiant"

            return "Dire"

        q=deque(senate)

        delete={"R":0, "D":0}

        while q:

            if dc["R"]==0:

                return "Dire"

            elif dc["D"]==0:

                return "Radiant"

            if delete[q[0]]>0:

                dc[q[0]]-=1

                delete[q[0]]-=1

                q.popleft()

                continue

            if q[0]=="R":

                delete["D"]+=1

            else:

                delete["R"]+=1

            q.append(q.popleft())
```

Proof:
<img width="679" height="396" alt="image" src="https://github.com/user-attachments/assets/a77c80b8-5151-4bc7-9995-e8ba1c0a9d39" />


## 1. Problem in my own words.

Given a string consisting of senators coming from two parties, Radiant and Dire, return the party who will announce victory. Each senator can make another senator from the opponent party lose his right to vote in the current and all following rounds. The voting continues till all the senators that have the right to vote are from the same party.

## 2. Key idea/pattern.

I created a dictionary dc to save the frequencies of each party. Then I converted the given string to a queue. I also created another dictionary delete to store how many senators from each party are waiting to be banned. Then while there is an element in the queue, if either party’s frequency in dc is 0, return the other party. Otherwise, check if the first element’s frequency in delete is greater than 0, which indicates that this senator has to be banned. If so, decrement its frequency in both delete and dc by 1 and pop the first element from the queue and continue to the next senator. Otherwise, increment the frequency of the opposite party in delete to record a ban against it. Then pop the first element from the queue and append it to the back so that this senator can also vote on the other around.

## 3. Step-by-step approach.

1. Create an empty dictionary dc and store the frequency of each party.

2. If dc has only one party, return "Radiant" if it is R. Otherwise, return "Dire".

3. Convert the given string to a queue q.

4. Create a dictionary delete with R and D initialized to 0.

5. While there is an element in the queue, if the frequency of R in dc is 0, return "Dire". If the frequency of D is 0, return "Radiant".

   - If the frequency of the first element in delete is greater than 0, decrement its frequency in both dc and delete by 1. Pop the first element from the queue and continue to the next senator.

   - Otherwise, if the first element is R, increment delete["D"] by 1. If it is D, increment delete["R"] by 1.

   - Pop the first element from the queue and append it to the back.

## 4. Walkthrough.

senate = "RD"

dc = {"R": 1, "D": 1}

q = ["R", "D"]

delete = {"R": 0, "D": 0}

| Q[0] | dc | delete | q |
| - | - | - | - |
| "R" | {"R": 1, "D": 1} | {"R": 0, "D": 1} | ["D", "R"] |
| "D" | {"R": 1, "D": 0} | {"R": 0, "D": 0} | ["R"] |
| "R" | {"R": 1, "D": 0} | {"R": 0, "D": 0} | ["R"] |

## 5. Complexity.

Time: O(n) - forming the dictionary and creating the queue takes O(n). During the voting, each iteration will either remove a senator or creates a ban for a senator, this makes the overall time complexity O(n).

Space: O(n) - I created two dictionaries which take constant space, O(1). The queue takes O(n) space.

## 6. Edge cases.

If all senators are from the same party, I returned the party and ended the function early.

If either party’s frequency in dc becomes 0, I return the other party.

If one party has more senators than the other, I still continue the voting since the winner also depends on the order of the senators.

## 7. Attempts and mistakes.

On my first attempt, I used j to find a senator from the opposite party. However, I used q.pop(), which removed the last element instead of the senator at j.

On another attempt, I used i to search for the opposite party and created a delete list to store senators which are to be banned.This makes it slow
