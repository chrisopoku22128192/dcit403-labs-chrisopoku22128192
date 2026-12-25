# FIPA-ACL compared with A2A

1. **Purpose:** both standardise how agents find each other and exchange messages, so agents built separately can work together.
2. **Message intent:** FIPA-ACL labels every message with a performative (request, inform, propose, refuse, failure). A2A exchanges tasks and messages with states rather than a fixed performative list.
3. **Discovery:** FIPA used a directory facilitator that agents register with. A2A uses agent cards that each agent publishes, describing its skills and how to reach it (my agent_cards.json).
4. **Technology:** FIPA came from 1990s agent platforms such as JADE. A2A is built on HTTP and JSON and designed for LLM-based agents from different vendors.
5. **In my lab:** I used FIPA performatives inside one Python program; A2A would matter if the venue and catering agents ran as separate services built by different teams.