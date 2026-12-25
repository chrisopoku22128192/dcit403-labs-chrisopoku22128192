```mermaid
sequenceDiagram
    participant customer as customer
    participant order_agent as order_agent
    participant kitchen_agent as kitchen_agent
    participant dispatch_agent as dispatch_agent
    participant rider_kofi as rider_kofi
    customer->>order_agent: request: {"item": "jollof with chicken", "qty": 2}
    order_agent->>kitchen_agent: request: {"task": "prepare", "order_id": "order-001", "item": "jol...
    kitchen_agent-->>order_agent: inform: {"order": "order-001", "minutes": 30}
    kitchen_agent->>dispatch_agent: request: {"task": "assign rider", "order": "order-001", "ready_in_...
    order_agent-->>customer: inform: {"order": "order-001", "status": "confirmed", "ready_in_m...
    dispatch_agent->>rider_kofi: request: {"task": "pick up", "order": "order-001"}
    rider_kofi-->>dispatch_agent: accept: {"order": "order-001"}
    dispatch_agent-->>customer: inform: {"order": "order-001", "status": "rider on the way", "rid...
```
