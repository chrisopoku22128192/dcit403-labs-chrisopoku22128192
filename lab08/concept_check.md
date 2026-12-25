# Lab 8: Architectural Design and AUML Interaction Diagrams: Concept Check

Answer in your own words before the Wednesday session (independent work). Your answers feed Section 2 of your lab report (Concept and classical root).

## Q1. Two functionalities both read and write the orders table and run one after the other. Should they be in the same agent? Why?

_Your answer:_Yes. They share the same data and run one after the other: high cohesion. Splitting them would add a message at every step and two agents writing the same table, which risks conflicting writes.


## Q2. List the eight fields of a Prometheus agent descriptor.

_Your answer:_Name, description, goals, percepts, actions, data used, interactions, cardinality.


## Q3. Which AUML fragment would you use for "if the rider is not free, try the next rider up to three times"?

_Your answer:_A loop fragment (up to 3 tries), followed by an alt for the case where every rider refuses. My diagram (b) and order-003's log show exactly this.


## Q4. What is the difference between a system overview diagram and an interaction diagram?

_Your answer:_A system overview is static: every agent, percept, action, data store and message type in one picture, with no time order. An interaction diagram is dynamic: the time order of messages between agents in one scenario, including alternatives and loops.

