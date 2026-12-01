```mermaid
---
config:
  flowchart:
    curve: linear
---
graph TD;
	__start__([<p>__start__</p>]):::first
	classify(classify)
	sentiment(sentiment)
	join(join)
	billing(billing)
	network(network)
	account(account)
	other(other)
	__end__([<p>__end__</p>]):::last
	__start__ --> classify;
	__start__ --> sentiment;
	classify --> join;
	join -.-> account;
	join -.-> billing;
	join -.-> network;
	join -.-> other;
	sentiment --> join;
	account --> __end__;
	billing --> __end__;
	network --> __end__;
	other --> __end__;
	classDef default fill:#f2f0ff,line-height:1.2
	classDef first fill-opacity:0
	classDef last fill:#bfb6fc
```
