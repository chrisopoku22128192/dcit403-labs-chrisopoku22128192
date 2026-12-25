# Chop Bar Delivery: Architectural Design

## Functionalities and data coupling
R = reads, W = writes.

| Functionality | Menu | Stock | Orders | Riders | Agent |
|---|---|---|---|---|---|
| Take order | R | | W | | Order |
| Check menu | R | | | | Order |
| Check and reserve stock | | R/W | | | Order |
| Confirm order to customer | | | R | | Order |
| Handle complaint | | | R | | Order |
| Estimate preparation time | R | | R | | Kitchen |
| Notify kitchen staff | | | R | | Kitchen |
| Mark order ready | | | W | | Kitchen |
| Assign rider | | | W | R/W | Dispatch |
| Track delivery | | | W | R | Dispatch |
| Send delivery updates | | | R | | Dispatch |

**Grouping:**
- **Order Agent:** the only agent that touches menu and stock together, and the only one that talks to the customer before cooking. Splitting check menu from check stock would add a message for every order item (high cohesion).
- **Kitchen Agent:** works on cooking time and kitchen staff, with no rider data.
- **Dispatch Agent:** the only one that uses rider data (low coupling).

All three share only the **orders** store, and each writes a different stage of an order (placed, ready, out for delivery), so they rarely conflict.

## System overview

```mermaid
flowchart LR
  C([Customer]) -- order / complaint --> OA[Order Agent]
  OA -- confirmation --> C
  OA <--> M[(Menu)]
  OA <--> S[(Stock)]
  OA -- request: prepare --> KA[Kitchen Agent]
  KA -- inform: prep time --> OA
  KA -- ticket --> K([Kitchen staff])
  K -- ready --> KA
  KA -- request: rider --> DA[Dispatch Agent]
  DA <--> R[(Riders)]
  DA -- request: pickup --> RD([Rider])
  RD -- accept / refuse --> DA
  DA -- delivery updates --> C
  OA <--> O[(Orders)]
  KA <--> O
  DA <--> O
  KA -. model call: estimate prep time .-> LLM{{LLM}}
```