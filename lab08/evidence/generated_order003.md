```mermaid
sequenceDiagram
    participant customer as customer
    participant order_agent as order_agent
    participant kitchen_agent as kitchen_agent
    participant dispatch_agent as dispatch_agent
    participant rider_kofi as rider_kofi
    participant rider_yaw as rider_yaw
    participant rider_abena as rider_abena
    customer->>order_agent: request: {"item": "banku and tilapia", "qty": 1}
    order_agent->>kitchen_agent: request: {"task": "prepare", "order_id": "order-003", "item": "ban...
    kitchen_agent-->>order_agent: inform: {"order": "order-003", "minutes": 50}
    kitchen_agent->>dispatch_agent: request: {"task": "assign rider", "order": "order-003", "ready_in_...
    order_agent-->>customer: inform: {"order": "order-003", "status": "confirmed", "ready_in_m...
    dispatch_agent->>rider_kofi: request: {"task": "pick up", "order": "order-003"}
    rider_kofi-->>dispatch_agent: refuse: {"order": "order-003", "reason": "busy"}
    dispatch_agent->>rider_yaw: request: {"task": "pick up", "order": "order-003"}
    rider_yaw-->>dispatch_agent: refuse: {"order": "order-003", "reason": "busy"}
    dispatch_agent->>rider_abena: request: {"task": "pick up", "order": "order-003"}
    rider_abena-->>dispatch_agent: refuse: {"order": "order-003", "reason": "busy"}
    dispatch_agent-->>order_agent: failure: {"order": "order-003", "reason": "no rider free after 3 t...
    order_agent-->>customer: inform: {"order": "order-003", "status": "delivery delayed", "off...
```
