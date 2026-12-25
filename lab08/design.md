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

## Agent descriptors

| Field | Order Agent | Kitchen Agent | Dispatch Agent |
|---|---|---|---|
| Description | Takes chat orders, checks menu and stock, confirms to the customer | Plans cooking: estimates time, tickets the kitchen, marks orders ready | Finds a free rider and keeps the customer updated |
| Goals | Order is accurate; customer knows the order and wait time | Food is ready on time; wait time is realistic | Order is delivered; customer knows where it is |
| Percepts | Customer message; menu and stock lookups; prep-time inform | Prepare request; kitchen "ready" signal | Rider request; rider accept or refuse; delivery status |
| Actions | Reserve stock; write order; message customer | Estimate prep time (model); send kitchen ticket; mark ready | Assign rider; message rider; send delivery updates |
| Data used | Menu (R), Stock (R/W), Orders (R/W) | Menu (R), Orders (R/W) | Riders (R/W), Orders (R/W) |
| Interactions | Customer; Kitchen Agent | Order Agent; Dispatch Agent; kitchen staff | Kitchen Agent; riders; customer |
| Cardinality | 1 | 1 | 1 (could run 2 at peak) |

## Diagram (a): successful order

```mermaid
sequenceDiagram
  participant C as Customer
  participant OA as Order Agent
  participant KA as Kitchen Agent
  participant DA as Dispatch Agent
  participant R as Rider
  C->>OA: request: 2 jollof with chicken
  Note over OA: check menu, reserve stock
  OA->>KA: request: prepare order 17
  KA->>OA: inform: ready in 20 min
  OA->>C: inform: order 17 confirmed, 20 min
  KA->>DA: request: rider for order 17
  DA->>R: request: pick up order 17
  R->>DA: accept
  DA->>C: inform: rider on the way
```

## Diagram (b): failure protocol

```mermaid
sequenceDiagram
  participant C as Customer
  participant OA as Order Agent
  participant KA as Kitchen Agent
  participant DA as Dispatch Agent
  participant R as Riders
  C->>OA: request: 2 waakye
  alt item unavailable
    OA->>C: refuse: waakye sold out, suggest jollof
  else item available
    OA->>KA: request: prepare order 18
    KA->>OA: inform: ready in 15 min
    OA->>C: inform: order 18 confirmed
    KA->>DA: request: rider for order 18
    loop up to 3 riders
      DA->>R: request: pick up order 18
      R->>DA: refuse: busy
    end
    alt no rider accepted
      DA->>OA: failure: no rider free
      OA->>C: inform: delivery delayed, pickup offered
    end
  end
```

## Generated diagram vs design (Step 3)
Generated from the message log: evidence/generated_order001.md and evidence/generated_order003.md.

| # | Difference | Which was right? |
|---|---|---|
| 1 | **Message order.** Design (a) shows the customer confirmed *before* Dispatch is asked for a rider. The log shows the Kitchen's rider request first. The Kitchen sends both messages at once, and the bus delivers them in the order sent. | The design assumed an order the code does not enforce. The two messages are independent, so the design should show them in a **par** block. |
| 2 | **Rider booked too early.** In both design and code, a rider is requested as soon as cooking starts, but the food is ready in 30 min (order-001) or 50 min (order-003). Kofi would wait half an hour. | Both wrong. Dispatch should be requested when the kitchen marks the order ready, or a few minutes before. |
| 3 | **Customer confirmed, then let down.** In order-003 the customer is told "confirmed, 50 min", and only afterwards that no rider is free. Stock is already reserved and the food is cooking. | Both wrong. The design (b) has the same flaw. Rider availability should be checked before promising delivery, or the confirmation should say "delivery to be confirmed". |
| 4 | **"Mark order ready" is missing in code.** The overview shows kitchen staff signalling "ready" to the Kitchen Agent; the code never models it. | Design right; code incomplete. This is also why difference 2 happened: without a ready event, nothing can trigger the rider request at the right time. |
| 5 | **Riders.** Design (b) shows one "Riders" lifeline; the log shows each rider separately (rider_kofi, rider_yaw, rider_abena). | Both fine. The design abstracts the pool; the log shows the loop's three real attempts. |
| 6 | **Model estimates.** The model said 30 min for 2 jollof (15 min a portion) and 50 min for 1 banku and tilapia (25 min a portion, 1 order cooking). The code's fallback would have said 30. | The range check (5–90) let 50 through. A tighter check against base time + queue would catch over-estimates. |