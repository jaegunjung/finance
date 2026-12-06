---
layout: post
deep_dive: true
post_tag: crypto
title: "양자 경고에 비트코인 2년 최저: 암호가 뚫린 걸까, 사이클 바닥일까?"
title_ko: "양자 경고에 비트코인 2년 최저: 암호가 뚫린 걸까, 사이클 바닥일까?"
title_en: "Quantum Warning Sends Bitcoin to a Two-Year Low: Broken Cryptography or a Cycle Bottom?"
date: 2026-12-05
categories: crypto
tags: [비트코인, 양자컴퓨터, 양자내성암호, BIP-360, BIP-361, 사이클저점, 실현가격, MVRV, 분할매수]
excerpt: "NSA의 양자 경고에 비트코인이 53,540달러 2년 최저를 찍고 41~44K까지 밀렸습니다. 장부가 뚫린 게 아니라 공개키가 드러난 코인의 미래 위험을 시장이 할인한 것입니다. 공격 경로와 일정, 비트코인의 대응, 사이클 저점 근거를 정리했습니다."
excerpt_ko: "NSA의 양자 경고에 비트코인이 53,540달러 2년 최저를 찍고 41~44K까지 밀렸습니다. 장부가 뚫린 게 아니라 공개키가 드러난 코인의 미래 위험을 시장이 할인한 것입니다. 공격 경로와 일정, 비트코인의 대응, 사이클 저점 근거를 정리했습니다."
excerpt_en: "An NSA quantum warning pushed bitcoin to a two-year low of $53,540 and then into the $41K-44K range. The ledger was not broken; the market priced in future risk to coins whose public keys are exposed. Attack paths, timelines, Bitcoin's upgrade options, and the case for a cycle bottom."
---

<iframe
  src="{{ '/crypto/btc-mini-chart.html' | relative_url }}"
  width="100%"
  height="280px"
  frameborder="0"
  style="border-radius:8px; margin-bottom:24px; border:1px solid #30363d; display:block;">
</iframe>

<div class="en-only" markdown="1">

**TL;DR: This crash does not mean Bitcoin's ledger was broken. The market priced in the risk that coins with exposed public keys could be stolen in the future, plus uncertainty over when a fix will arrive. Time, price and valuation all overlap with past cycle-bottom zones, so while I'm leaving room for the $30Ks, I plan to buy in installments with a position size I'm comfortable with and hold until the next cycle peak.**

Detailed materials are linked at the end of this post.

## What Happened: A Quantum Warning and a Two-Year Low

On Dec 2–3, the NSA, CISA and the White House's cyber office recommended immediately accelerating the transition to post-quantum cryptography (encryption that is hard to break even with a quantum computer), citing undisclosed "discoveries" by AI companies. They explicitly said the threat is not immediate or widespread, but the warning gained weight when eight big tech companies, including Apple, Google, Microsoft, OpenAI and Anthropic, jointly called for the transition. Cloudflare CEO Matthew Prince then said to assume that RSA and elliptic-curve cryptography are all affected — and Bitcoin signatures use elliptic curves (TIKR, Euronews, 2026.12.3).

Price reacted immediately. On Dec 3, bitcoin fell about 10% to $53,540, a two-year low, and then slid further into the $41,000–44,000 range. That is more than 60% below the October 2025 peak (about $125,000) (The Crypto Times, 2026.12.3).

### Flows: Leveraged Holders Are Wobbling

- **MSTR·STRC**: MSTR fell 14% in a single day, and STRC preferred stock closed at $93.95 (par $100) (StockAnalysis).
- **Strategy's spending**: Last week it spent more than three times as much buying STRC ($227.1M) as buying bitcoin ($71.5M) (SEC 8-K, 2026.11.30). In other words, it is spending to defend its preferred stock price rather than adding bitcoin.
- **Trump Media**: The loan-to-value ratio on its bitcoin-backed loan rose to about 87% (BeInCrypto).

### Responses: Binance Announces a Move, Experts Split

Binance announced that it will move its cold wallet to new addresses whose public keys have not been exposed (no timeline set), and said it will invest at least $10M in quantum-security research (Investing.com, 2026.12.5). The exposed address holds about 248,598 BTC. Michael Saylor said no attack has been publicly demonstrated and that Bitcoin can be upgraded. By contrast, one co-author of BIP-360, a quantum-defense proposal, said they sold part of their holdings after the warning — reactions were split even among experts.

## What Is at Risk: Signatures, Not the Ledger

Bitcoin keys are derived in the order seed phrase → private key → public key → address, and every step is one-way. A seed phrase is a random number converted into words that are easy to write down; feeding it into a hash function produces the private key. Reversing these steps is practically impossible for classical computers.

<figure style="margin:1.4em 0 1.8em">
<div style="background:#fff;border:1px solid #e3e3e3;border-radius:8px;padding:12px;max-width:460px;margin:0 auto">
<svg viewBox="0 0 420 452" width="100%" role="img" aria-label="Bitcoin key derivation flow: seed phrase, private key, public key and address, each derived one-way. A dashed line marks the risk of a quantum computer reversing the public key into the private key" style="display:block;font-family:inherit">
<defs><marker id="e1g" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L10 5L0 10z" fill="#888"/></marker><marker id="e1r" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L10 5L0 10z" fill="#D85A30"/></marker></defs>
<rect x="190" y="16" width="214" height="58" rx="8" fill="#E1F5EE" stroke="#1D9E75" stroke-width="1.5"/>
<text x="297" y="41" font-size="16" font-weight="700" text-anchor="middle" fill="#1f2328">Seed phrase</text>
<text x="297" y="61" font-size="14" text-anchor="middle" fill="#0F6E56">Secret</text>
<rect x="190" y="136" width="214" height="58" rx="8" fill="#E1F5EE" stroke="#1D9E75" stroke-width="1.5"/>
<text x="297" y="161" font-size="16" font-weight="700" text-anchor="middle" fill="#1f2328">Private key</text>
<text x="297" y="181" font-size="14" text-anchor="middle" fill="#0F6E56">Secret</text>
<rect x="190" y="256" width="214" height="58" rx="8" fill="#FAECE7" stroke="#D85A30" stroke-width="1.5"/>
<text x="297" y="281" font-size="16" font-weight="700" text-anchor="middle" fill="#1f2328">Public key</text>
<text x="297" y="301" font-size="14" text-anchor="middle" fill="#B0461F">Revealed when spending</text>
<rect x="190" y="376" width="214" height="58" rx="8" fill="#F2F2F2" stroke="#9A9A9A" stroke-width="1.5"/>
<text x="297" y="401" font-size="16" font-weight="700" text-anchor="middle" fill="#1f2328">Address</text>
<text x="297" y="421" font-size="14" text-anchor="middle" fill="#555">Anyone can look up</text>
<line x1="297" y1="76" x2="297" y2="132" stroke="#888" stroke-width="1.6" marker-end="url(#e1g)"/>
<line x1="297" y1="196" x2="297" y2="252" stroke="#888" stroke-width="1.6" marker-end="url(#e1g)"/>
<line x1="297" y1="316" x2="297" y2="372" stroke="#888" stroke-width="1.6" marker-end="url(#e1g)"/>
<text x="307" y="109" font-size="14" fill="#666">one-way</text>
<text x="307" y="229" font-size="14" fill="#666">one-way</text>
<text x="307" y="349" font-size="14" fill="#666">one-way</text>
<path d="M186 290 C 120 280, 120 170, 182 162" fill="none" stroke="#D85A30" stroke-width="2" stroke-dasharray="6 4" marker-end="url(#e1r)"/>
<text x="128" y="218" font-size="15" font-weight="700" text-anchor="end" fill="#D85A30">Quantum</text>
<text x="128" y="242" font-size="15" font-weight="700" text-anchor="end" fill="#D85A30">reversal risk</text>
</svg>
</div>
<figcaption style="font-size:0.85em;color:var(--text-secondary);text-align:center;margin-top:8px">Figure 1. Key derivation flow. Every step is one-way; the red dashed line marks where a quantum computer would attack.</figcaption>
</figure>

The only weak point is deriving the private key from the public key. Shor's algorithm, run on a quantum computer, can solve this problem by exploiting the mathematical structure (periodicity) of elliptic curves. An address, by contrast, is the public key hashed with SHA-256 and RIPEMD-160, which leaves no structure for Shor to exploit, because hashing scrambles and truncates information. Even a quantum computer gets only a square-root speedup from Grover's algorithm, so a 160-bit address still takes about 2^80 operations.

Then why not sign with hashes alone from the start? For nodes to verify a signature without the private key, there has to be a mathematical relationship between the private key, the public key and the signature. Hash-only signature schemes (Lamport, SLH-DSA) do exist, but their signatures are much larger, so Satoshi chose small, fast elliptic curves.

| Item | Public on the ledger? | Quantum risk |
|---|---|---|
| Addresses, balances, transaction history | Always visible to anyone | None (protected by hashing and proof-of-work) |
| Public key | Revealed when spending; Taproot (bc1p) and early addresses reveal it from the start | Yes |
| Private key, seed phrase | Never revealed | Can be derived once the public key is exposed |

In other words, **the fact that anyone can see addresses and balances is not the problem.** It is an intentional design that lets every node check for forgery directly, without a bank, while owners appear only as addresses — a pseudonymous structure. The problem is addresses whose public keys are already exposed.

| Address type | Public key status | After Q-Day |
|---|---|---|
| 1… / 3… / bc1q… (receive only) | Hidden by a hash | Safe (careful only at the moment of spending) |
| Reused address (has spent before) | Exposed | At risk |
| bc1p… (Taproot) | Exposed from the start | At risk |
| bc1z… (BIP-360, not activated) | Hidden + extensible to post-quantum signatures | Safe |

Q-Day here means the day a quantum computer can actually crack Bitcoin keys. Satoshi's genesis-block address (about 57.73 BTC) and Binance's cold wallet are both addresses with exposed public keys (mempool.space).

## Two Attack Paths: A 10-Minute Race vs. No Time Limit

An attacker does not alter someone else's transaction; they use the recovered private key to write a new one. That lets them choose the recipient, amount and fee, but they cannot send more than the coins that key can unlock (nodes reject anything above that), and past ledger records do not change. There are two attack paths.

<figure style="margin:1.4em 0 1.8em">
<div style="background:#fff;border:1px solid #e3e3e3;border-radius:8px;padding:12px;display:flex;flex-wrap:wrap;gap:12px;justify-content:center">
<svg viewBox="0 0 300 404" role="img" aria-label="Short-term exposure attack path: transaction appears in mempool, public key copied, private key derived in about 9 to 12 minutes, higher-fee replacement, miner picks the attacker transaction" style="display:block;flex:1 1 260px;max-width:340px;font-family:inherit">
<defs><marker id="e2a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L10 5L0 10z" fill="#888"/></marker></defs>
<rect x="10" y="8" width="280" height="54" rx="8" fill="#FAECE7" stroke="#D85A30" stroke-width="1.5"/>
<text x="150" y="31" font-size="16" font-weight="700" text-anchor="middle" fill="#1f2328">Short-term exposure</text>
<text x="150" y="51" font-size="13" text-anchor="middle" fill="#B0461F">Must finish in ~10 minutes</text>
<line x1="150" y1="64" x2="150" y2="80" stroke="#888" stroke-width="1.5" marker-end="url(#e2a)"/>
<rect x="20" y="84" width="260" height="44" rx="6" fill="#F2F2F2" stroke="#9A9A9A"/>
<text x="150" y="111" font-size="14" text-anchor="middle" fill="#1f2328">① Spend tx appears in mempool</text>
<line x1="150" y1="130" x2="150" y2="146" stroke="#888" stroke-width="1.5" marker-end="url(#e2a)"/>
<rect x="20" y="150" width="260" height="44" rx="6" fill="#F2F2F2" stroke="#9A9A9A"/>
<text x="150" y="177" font-size="14" text-anchor="middle" fill="#1f2328">② Copy the public key</text>
<line x1="150" y1="196" x2="150" y2="212" stroke="#888" stroke-width="1.5" marker-end="url(#e2a)"/>
<rect x="20" y="216" width="260" height="44" rx="6" fill="#FAECE7" stroke="#D85A30" stroke-width="1.5"/>
<text x="150" y="243" font-size="14" font-weight="700" text-anchor="middle" fill="#1f2328">③ Derive private key (~9–12 min)</text>
<line x1="150" y1="262" x2="150" y2="278" stroke="#888" stroke-width="1.5" marker-end="url(#e2a)"/>
<rect x="20" y="282" width="260" height="44" rx="6" fill="#F2F2F2" stroke="#9A9A9A"/>
<text x="150" y="309" font-size="14" text-anchor="middle" fill="#1f2328">④ Higher-fee replacement tx</text>
<line x1="150" y1="328" x2="150" y2="344" stroke="#888" stroke-width="1.5" marker-end="url(#e2a)"/>
<rect x="20" y="348" width="260" height="44" rx="6" fill="#F2F2F2" stroke="#9A9A9A"/>
<text x="150" y="375" font-size="14" text-anchor="middle" fill="#1f2328">⑤ Miner picks the attacker's tx</text>
</svg>
<svg viewBox="0 0 300 404" role="img" aria-label="Long-term exposure attack path: find exposed public keys, pick large balances, derive private key, move the entire balance, recorded with a valid signature" style="display:block;flex:1 1 260px;max-width:340px;font-family:inherit">
<defs><marker id="e2b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L10 5L0 10z" fill="#888"/></marker></defs>
<rect x="10" y="8" width="280" height="54" rx="8" fill="#FAECE7" stroke="#D85A30" stroke-width="1.5"/>
<text x="150" y="31" font-size="16" font-weight="700" text-anchor="middle" fill="#1f2328">Long-term exposure</text>
<text x="150" y="51" font-size="13" text-anchor="middle" fill="#B0461F">No time limit</text>
<line x1="150" y1="64" x2="150" y2="80" stroke="#888" stroke-width="1.5" marker-end="url(#e2b)"/>
<rect x="20" y="84" width="260" height="44" rx="6" fill="#F2F2F2" stroke="#9A9A9A"/>
<text x="150" y="111" font-size="14" text-anchor="middle" fill="#1f2328">① Find exposed public keys</text>
<line x1="150" y1="130" x2="150" y2="146" stroke="#888" stroke-width="1.5" marker-end="url(#e2b)"/>
<rect x="20" y="150" width="260" height="44" rx="6" fill="#F2F2F2" stroke="#9A9A9A"/>
<text x="150" y="177" font-size="14" text-anchor="middle" fill="#1f2328">② Pick large balances</text>
<line x1="150" y1="196" x2="150" y2="212" stroke="#888" stroke-width="1.5" marker-end="url(#e2b)"/>
<rect x="20" y="216" width="260" height="44" rx="6" fill="#FAECE7" stroke="#D85A30" stroke-width="1.5"/>
<text x="150" y="243" font-size="14" font-weight="700" text-anchor="middle" fill="#1f2328">③ Derive private key (days OK)</text>
<line x1="150" y1="262" x2="150" y2="278" stroke="#888" stroke-width="1.5" marker-end="url(#e2b)"/>
<rect x="20" y="282" width="260" height="44" rx="6" fill="#F2F2F2" stroke="#9A9A9A"/>
<text x="150" y="309" font-size="14" text-anchor="middle" fill="#1f2328">④ Move the entire balance</text>
<line x1="150" y1="328" x2="150" y2="344" stroke="#888" stroke-width="1.5" marker-end="url(#e2b)"/>
<rect x="20" y="348" width="260" height="44" rx="6" fill="#F2F2F2" stroke="#9A9A9A"/>
<text x="150" y="375" font-size="14" text-anchor="middle" fill="#1f2328">⑤ Recorded with a valid signature</text>
</svg>
</div>
<figcaption style="font-size:0.85em;color:var(--text-secondary);text-align:center;margin-top:8px">Figure 2. Two attack paths. On the left, a race that must finish within about 10 minutes, before the next block; on the right, no time limit, so it becomes feasible first, even with early quantum computers.</figcaption>
</figure>

### Short-Term Exposure: Mempool Hijacking

When you send a spending transaction, the public key appears in the mempool so that nodes can verify the signature. The attacker has to compute the private key from that public key and broadcast a higher-fee replacement transaction so that miners pick theirs. It is a race that must finish before the next block, about 10 minutes on average (Google's estimated computation time: about 9–12 minutes). It requires a high-performance quantum computer, and the defense is post-quantum signatures.

### Long-Term Exposure: Attacking Already-Exposed Public Keys

Balances whose public keys are already on the ledger face no time limit. An attacker can pick a large balance, spend days deriving the private key, and then move the entire balance with a valid signature. That is why **this is the path that becomes feasible first, even with early quantum computers.** The defense is to move coins to new addresses with hidden public keys before Q-Day, or to freeze coins that are never moved. This is why Binance announced it would move its cold wallet first.

## When Could It Happen? About 1,200 Logical Qubits

- **Required resources**: Google Quantum AI (March 2026) estimated that fewer than 500,000 physical qubits — about 1,200 logical qubits (error-corrected qubits usable for real computation) — could crack a Bitcoin key within minutes (heise). That is about one-twentieth of the previous estimate (about 9 million).
- **Where things stand**: The records are QuEra's 96 logical qubits (January 2026, Nature) and IBM's 70 (July 2026). That is still more than 10x short of the requirement, and machines also need to run tens of millions of operations without error.
- **Company roadmaps**: IonQ targets 1,600 by 2028, QuEra 1,000+ by 2028–2029, and IBM 200 by 2029 (2,000 after 2033). Past roadmaps, however, have often slipped.

<figure style="margin:1.4em 0 1.8em">
<div style="background:#fff;border:1px solid #e3e3e3;border-radius:8px;padding:12px">
<svg viewBox="0 0 570 346" width="100%" role="img" aria-label="Logical qubit demonstrations and company roadmaps on a log scale. Best demonstration is 96; company targets are 100 to 2,000 in 2028 to 2033; about 1,200 are needed to break Bitcoin" style="display:block;font-family:inherit">
<text x="60" y="20" font-size="15" fill="#555">Logical qubits (log scale)</text>
<line x1="60" y1="30" x2="540" y2="30" stroke="#eee"/><line x1="60" y1="97.5" x2="540" y2="97.5" stroke="#eee"/><line x1="60" y1="165" x2="540" y2="165" stroke="#eee"/><line x1="60" y1="232.5" x2="540" y2="232.5" stroke="#eee"/>
<line x1="60" y1="300" x2="540" y2="300" stroke="#9A9A9A"/>
<text x="52" y="34" font-size="15" text-anchor="end" fill="#666">10,000</text><text x="52" y="101.5" font-size="15" text-anchor="end" fill="#666">1,000</text><text x="52" y="169" font-size="15" text-anchor="end" fill="#666">100</text><text x="52" y="236.5" font-size="15" text-anchor="end" fill="#666">10</text><text x="52" y="304" font-size="15" text-anchor="end" fill="#666">1</text>
<g font-size="15" text-anchor="middle" fill="#666"><text x="60" y="326">2024</text><text x="113.3" y="326">2025</text><text x="166.7" y="326">2026</text><text x="220" y="326">2027</text><text x="273.3" y="326">2028</text><text x="326.7" y="326">2029</text><text x="380" y="326">2030</text><text x="433.3" y="326">2031</text><text x="486.7" y="326">2032</text><text x="540" y="326">2033</text></g>
<circle cx="400" cy="250" r="5" fill="#555"/><text x="410" y="256" font-size="16" fill="#333">Demonstrated</text>
<circle cx="400" cy="274" r="5" fill="#fff" stroke="#555" stroke-width="1.8"/><text x="410" y="280" font-size="16" fill="#333">Company target</text>
<line x1="60" y1="92.2" x2="540" y2="92.2" stroke="#D85A30" stroke-width="1.8" stroke-dasharray="6 4"/>
<text x="64" y="62" font-size="16" font-weight="700" fill="#D85A30">Needed to break</text><text x="64" y="85" font-size="16" font-weight="700" fill="#D85A30">Bitcoin ≈ 1,200</text>
<circle cx="108" cy="300" r="5" fill="#555"/><text x="116" y="294" font-size="16" fill="#333">Google 1</text>
<circle cx="158.7" cy="186.5" r="5" fill="#555"/><text x="151" y="206" font-size="16" text-anchor="end" fill="#333">Quantinuum 48</text>
<circle cx="169.3" cy="166.2" r="5" fill="#555"/><text x="162" y="157" font-size="16" text-anchor="end" fill="#333">QuEra 96</text>
<circle cx="196" cy="175.5" r="5" fill="#555"/><text x="204" y="186" font-size="16" fill="#333">IBM 70</text>
<circle cx="273.3" cy="165" r="5" fill="#fff" stroke="#555" stroke-width="1.8"/><text x="281" y="188" font-size="16" fill="#333">Google ~100</text>
<circle cx="273.3" cy="83.7" r="5" fill="#fff" stroke="#555" stroke-width="1.8"/><text x="283" y="80" font-size="16" fill="#333">IonQ 1,600</text>
<circle cx="326.7" cy="97.5" r="5" fill="#fff" stroke="#555" stroke-width="1.8"/><text x="326.7" y="125" font-size="16" text-anchor="middle" fill="#333">QuEra 1,000+</text>
<circle cx="326.7" cy="144.7" r="5" fill="#fff" stroke="#555" stroke-width="1.8"/><text x="335" y="149" font-size="16" fill="#333">IBM 200</text>
<circle cx="540" cy="77.2" r="5" fill="#fff" stroke="#555" stroke-width="1.8"/><text x="536" y="64" font-size="16" text-anchor="end" fill="#333">IBM 2,000</text>
</svg>
</div>
<figcaption style="font-size:0.85em;color:var(--text-secondary);text-align:center;margin-top:8px">Figure 3. Demonstrated logical qubits (filled) and company roadmaps (hollow). Sources: coverage of the Google Quantum AI white paper (heise), Nature, IBM·IonQ·QuEra roadmaps; redrawn.</figcaption>
</figure>

- **Expert survey**: A Global Risk Institute survey (March 2026) put the probability at 28–49% within 10 years and 51–70% within 15 years.
- **Attack cost**: Ledger's CTO estimated that even if AI found an algorithm for classical computers, an attack would cost about 80x the amount that could be stolen (CoinNess). That, however, is a classical-attack scenario; Shor works on a fundamentally different kind of computation, so costs would plunge once the machine exists.
- **The AI variable**: So far, algorithmic improvements, not hardware, are what pulled the timeline forward. If AI lowers the requirement further, the 2028–2029 company targets alone could reach it. Meanwhile, the bottleneck on the defense side — human consensus — does not get faster with AI.

Overall, the central scenario for a quantum computer capable of a real attack is the early-to-mid 2030s, and if AI lowers the required resources further, 2028–2030 remains a tail risk.

## Can Bitcoin Change?

The idea that Bitcoin is "code that never changes" is a misconception. It has in fact changed several times, and how long that took varied widely by type.

| Type | Examples | Time taken |
|---|---|---|
| Emergency patch | 2010 inflation bug, 2013 chain split, 2018 double-spend bug | Hours to days |
| Opt-in upgrade | Taproot (proposed 2018, activated November 2021) | About 3 years |
| Conflicting interests | SegWit (2017, Bitcoin Cash split) | About 2 years |
| User migration | Real-world adoption of SegWit and Taproot | Years after activation |

The solutions on the table fall into four parts.

| Component | Role | Past analog | Status |
|---|---|---|---|
| BIP-360 (P2MR, bc1z) | New address type that hides the public key; a container for post-quantum signatures | Taproot-style (opt-in) | Draft, no activation timeline |
| Post-quantum signatures (SHRINCS, SLH-DSA, etc.) | New signatures that also stop mempool hijacking | Taproot-style (opt-in) | SHRINCS BIP published August 2026, running on Liquid |
| BIP-361 (freeze) | Phases out old signatures over five years and freezes coins that were not moved | SegWit-style (contested) | Draft, confiscation controversy |
| Recovery mechanism | Unlocks frozen coins with seed-phrase proof | TBD | Idea stage |

BIP-360 is essentially Taproot without the key path (Safeheron). The part that is easy to misunderstand is the **freeze**. A freeze is not an action taken by a government or a company. It is **a change to the consensus rules** so that, after a set date, transactions carrying old signatures are treated as invalid — the coins are not moved to anyone; nobody can move them. Developers propose it, and node operators and miners have to adopt it; if consensus breaks, the chain could split (Decrypt, CoinDesk).

Signature size is another challenge. Today's Schnorr signatures are 64 bytes, while ML-DSA is about 3,300 bytes, SLH-DSA about 7,900 bytes and SHRINCS about 580 bytes (Cointelegraph). In the end, the key question is **whether the opt-in upgrade (BIP-360 and new signatures) can be separated from the freeze debate and handled at Taproot speed.** If a crisis looks imminent, it could be compressed into months, like past emergency patches.

## Is This a Cycle Bottom? Time, Drawdown, Valuation, Sentiment

Separate from the quantum issue, price is in the late stage of a bear market in the four-year halving cycle. I compared four aspects — time, drawdown, valuation and sentiment — against past bottom zones (see the [crypto page](/crypto/) for the halving cycle chart).

<figure style="margin:1.4em 0 1.8em">
<div style="background:#fff;border:1px solid #e3e3e3;border-radius:8px;padding:12px">
<svg viewBox="0 0 560 384" width="100%" role="img" aria-label="Peaks, troughs and drawdowns by cycle: $1,127 (Nov 2013) to $172 (Jan 2015) -84.7%; $19,665 (Dec 2017) to $3,217 (Dec 2018) -83.6%; $67,617 (Nov 2021) to $15,742 (Nov 2022) -76.7%; $124,774 (Oct 2025) to $43,042 (Dec 5, 2026) -65.5%, ongoing" style="display:block;font-family:inherit">
<text x="20" y="22" font-size="15" fill="#555">Peak → trough drawdown</text>
<line x1="20" y1="92" x2="540" y2="92" stroke="#9A9A9A"/>
<rect x="48" y="92" width="84" height="186.3" rx="3" fill="#E8E8E8" stroke="#9A9A9A"/>
<text x="90" y="56" font-size="15" font-weight="700" text-anchor="middle" fill="#1f2328">Peak $1,127</text>
<text x="90" y="78" font-size="14" text-anchor="middle" fill="#666">Nov 30, 2013</text>
<text x="90" y="264.3" font-size="18" font-weight="700" text-anchor="middle" fill="#1f2328">-84.7%</text>
<text x="90" y="299.3" font-size="15" font-weight="700" text-anchor="middle" fill="#1f2328">Trough $172</text>
<text x="90" y="319.3" font-size="14" text-anchor="middle" fill="#666">Jan 14, 2015</text>
<text x="90" y="350" font-size="17" text-anchor="middle" fill="#1f2328">2013→2015</text>
<text x="90" y="374" font-size="15" text-anchor="middle" fill="#666">Halving +26 mo</text>
<rect x="173" y="92" width="84" height="183.9" rx="3" fill="#E8E8E8" stroke="#9A9A9A"/>
<text x="215" y="56" font-size="15" font-weight="700" text-anchor="middle" fill="#1f2328">Peak $19,665</text>
<text x="215" y="78" font-size="14" text-anchor="middle" fill="#666">Dec 16, 2017</text>
<text x="215" y="261.9" font-size="18" font-weight="700" text-anchor="middle" fill="#1f2328">-83.6%</text>
<text x="215" y="296.9" font-size="15" font-weight="700" text-anchor="middle" fill="#1f2328">Trough $3,217</text>
<text x="215" y="316.9" font-size="14" text-anchor="middle" fill="#666">Dec 15, 2018</text>
<text x="215" y="350" font-size="17" text-anchor="middle" fill="#1f2328">2017→2018</text>
<text x="215" y="374" font-size="15" text-anchor="middle" fill="#666">Halving +29 mo</text>
<rect x="298" y="92" width="84" height="168.7" rx="3" fill="#E8E8E8" stroke="#9A9A9A"/>
<text x="340" y="56" font-size="15" font-weight="700" text-anchor="middle" fill="#1f2328">Peak $67,617</text>
<text x="340" y="78" font-size="14" text-anchor="middle" fill="#666">Nov 9, 2021</text>
<text x="340" y="246.7" font-size="18" font-weight="700" text-anchor="middle" fill="#1f2328">-76.7%</text>
<text x="340" y="281.7" font-size="15" font-weight="700" text-anchor="middle" fill="#1f2328">Trough $15,742</text>
<text x="340" y="301.7" font-size="14" text-anchor="middle" fill="#666">Nov 10, 2022</text>
<text x="340" y="350" font-size="17" text-anchor="middle" fill="#1f2328">2021→2022</text>
<text x="340" y="374" font-size="15" text-anchor="middle" fill="#666">Halving +30 mo</text>
<rect x="423" y="92" width="84" height="144.1" rx="3" fill="#FAECE7" stroke="#D85A30" stroke-width="1.8" stroke-dasharray="6 3"/>
<text x="465" y="56" font-size="15" font-weight="700" text-anchor="middle" fill="#D85A30">Peak $124,774</text>
<text x="465" y="78" font-size="14" text-anchor="middle" fill="#B0461F">Oct 7, 2025</text>
<text x="465" y="222.1" font-size="18" font-weight="700" text-anchor="middle" fill="#D85A30">-65.5%</text>
<text x="465" y="257.1" font-size="15" font-weight="700" text-anchor="middle" fill="#D85A30">Trough $43,042</text>
<text x="465" y="277.1" font-size="14" text-anchor="middle" fill="#B0461F">Dec 5, 2026</text>
<text x="465" y="350" font-size="17" font-weight="700" text-anchor="middle" fill="#D85A30">2025→now</text>
<text x="465" y="374" font-size="15" text-anchor="middle" fill="#D85A30">Halving +32 mo+</text>
</svg>
</div>
<figcaption style="font-size:0.85em;color:var(--text-secondary);text-align:center;margin-top:8px">Figure 4. Peak and trough prices and dates by cycle, peak-to-trough drawdown, and months from halving to trough. The current cycle's trough is the lowest price through Dec 5 and is still in progress. Source: jjanalysis.com halving cycle data.</figcaption>
</figure>

- **Time**: The time from halving to bottom has lengthened from 26 → 29 → 30 months, and this cycle is at month 32, the latest yet. The next halving is around April 2028.
- **Drawdown**: Peak-to-trough declines are shrinking, and this cycle is at -66% so far. On the other hand, this time the trough has fallen below the previous cycle's peak (to 63.7% of it), which is deeper than in the past.
- **Shrinking upside multiples**: The multiple from the prior trough to the next peak has shrunk from 564x → 114x → 21x → 7.9x. As the market matures, volatility is getting smaller.
- **Sentiment and volume**: The daily RSI dropped below the oversold line, and volume surged along with the crash — a textbook picture of capitulation (TradingView).

### Reviewing a YouTube Bottom Thesis

A Dec 4 video from the Korean YouTube channel 쉽알남 uses six arguments to call the current level an "accumulation zone," and estimates a bottom range of $39,057–46,525 (center $42,628). Here is how each argument holds up.

| Argument | The video's claim | Assessment |
|---|---|---|
| Realized price | Every bear-market bottom came with price below realized price. Bottom multiples 0.42→0.56→0.69→0.75; this cycle estimated at about 0.815x | **Valid.** The most reliable indicator. But extrapolating a multiple from four points is weak, and realized price itself is falling |
| MVRV | Below 1 is historically bottom territory; 1.011 as of 12/3 | **Valid.** But it is effectively the same indicator as realized price, not independent evidence |
| Halving timing | The previous three cycles bottomed 600–500 days before the halving; now 494 days before | **Partly valid.** Directional reference only; a sample of three |
| Quarterly returns | Q4 two years before the halving is weak; Q1–Q2 of the following year recover | **Weak.** Small sample, and Q4 is still in progress |
| Rate-hike analogy | Similar to the path after the first hike in 2022 (about -30%) | **Weak.** Rate levels and the environment are different |

Realized price is the average of the prices at which every coin last moved — roughly the whole market's average cost basis. Price divided by realized price is MVRV; below 1 means the market as a whole is, on average, at a loss.

<figure style="margin:1.4em 0 1.8em">
<div style="background:#fff;border:1px solid #e3e3e3;border-radius:8px;padding:12px">
<svg viewBox="0 0 560 306" width="100%" role="img" aria-label="Price to realized price multiple at bear-market bottoms: 0.42 in 2011, 0.56 in 2015, 0.69 in 2018, 0.75 in 2022; this cycle estimated at 0.815x (about $42,600); 1.01x as of Dec 3" style="display:block;font-family:inherit">
<text x="50" y="18" font-size="15" fill="#555">Price ÷ realized price at bear-market bottoms</text>
<line x1="50" y1="240" x2="540" y2="240" stroke="#eee"/><line x1="50" y1="180" x2="540" y2="180" stroke="#eee"/><line x1="50" y1="120" x2="540" y2="120" stroke="#eee"/>
<line x1="50" y1="270" x2="540" y2="270" stroke="#9A9A9A"/>
<g font-size="15" text-anchor="end" fill="#666"><text x="44" y="244">0.4</text><text x="44" y="184">0.6</text><text x="44" y="124">0.8</text><text x="44" y="64">1.0</text></g>
<line x1="50" y1="60" x2="540" y2="60" stroke="#777" stroke-width="1.4" stroke-dasharray="5 4"/>
<text x="56" y="52" font-size="16" fill="#555">Realized price (MVRV 1)</text>
<polyline points="90,234 185,192 280,153 375,135" fill="none" stroke="#555" stroke-width="2"/>
<line x1="375" y1="135" x2="490" y2="115.5" stroke="#555" stroke-width="1.8" stroke-dasharray="5 4"/>
<circle cx="90" cy="234" r="5" fill="#555"/><circle cx="185" cy="192" r="5" fill="#555"/><circle cx="280" cy="153" r="5" fill="#555"/><circle cx="375" cy="135" r="5" fill="#555"/>
<g font-size="16" text-anchor="middle" fill="#1f2328"><text x="90" y="222">0.42x</text><text x="185" y="180">0.56x</text><text x="280" y="141">0.69x</text><text x="375" y="123">0.75x</text></g>
<circle cx="490" cy="115.5" r="5.5" fill="#fff" stroke="#555" stroke-width="2"/>
<text x="490" y="140" font-size="16" font-weight="700" text-anchor="middle" fill="#1f2328">Est. 0.815x</text>
<text x="490" y="166" font-size="16" text-anchor="middle" fill="#555">≈ $42,600</text>
<circle cx="490" cy="57" r="6" fill="#D85A30"/>
<text x="490" y="40" font-size="16" font-weight="700" text-anchor="middle" fill="#D85A30">Dec 3: 1.01x</text>
<g font-size="16" text-anchor="middle" fill="#666"><text x="90" y="294">2011</text><text x="185" y="294">2015</text><text x="280" y="294">2018</text><text x="375" y="294">2022</text><text x="490" y="294">This cycle</text></g>
</svg>
</div>
<figcaption style="font-size:0.85em;color:var(--text-secondary);text-align:center;margin-top:8px">Figure 5. Price-to-realized-price multiple at bear-market bottoms and this cycle's estimate. Source: redrawn from figures in the 쉽알남 YouTube video (2026.12.4).</figcaption>
</figure>

Overall, the valid arguments are realized price/MVRV (effectively one argument) and halving timing. The current price of $41–44K is within the video's estimated range. However, the video treats this security issue as a one-off event like the Luna collapse, so **it does not reflect protocol-level quantum risk or the shifting flows of leveraged holders such as Strategy.** Historically, it took about three years from a bottom to the next peak (12–18 months after the halving), which should also be taken into account.

## Scenarios and Checklist

| Scenario | Path | Market impact |
|---|---|---|
| Smooth | BIP-360 and new signatures activate within 2–3 years like Taproot; institutions migrate first; the freeze is debated separately | Discount unwinds, recovery |
| Delayed | The whole timeline gets tied up in the freeze debate | Repeated sell-offs, lingering uncertainty |
| Emergency | Emergency activation within months on signs that Q-Day is imminent | Short-term chaos, risk of bugs and a split |
| Failure (tail risk) | Q-Day before preparation, major theft, chain split | Large supply shock |

Even if the patch arrives on time, the remaining issue is **supply**. Coins with exposed public keys are estimated at anywhere from about 6.9 million BTC (Project Eleven) to more than 34% of total supply (BIP-361 proposal). Institutional coins with active owners can be moved quickly after activation, but ownerless coins such as Satoshi's would be permanently removed from supply if frozen — and if they are not frozen, hackers could dump them on the market. It is a kind of Mt. Gox-style supply shock. I think freezing them and then letting only the real owners slowly withdraw with seed-phrase proof is the path that minimizes the market shock.

### Signals to Watch

1. Whether BIP-360 enters activation discussions, and whether it proceeds separately from the freeze debate
2. Whether post-quantum signature schemes converge on one
3. Migration timelines and actual progress at large institutions such as Binance
4. What the "discovery" the NSA mentioned actually is (a quantum algorithm improvement or a classical breakthrough)
5. Whether demonstrated logical qubits exceed several hundred
6. Strategy's defense of STRC, whether it buys or sells bitcoin, and margin calls on leveraged holders

## My Investment View

This decline comes from bad news about the core of Bitcoin's design (its signatures), so it is different in nature from past exchange hacks. But the integrity of the ledger and the 21 million supply cap are intact, solutions and an upgrade path exist, and Bitcoin has actually changed in the past. In my view, this is less an event that sends it to zero and more a catalyst where uncertainty about timing and supply pushes price down one more time inside the cycle-bottom zone and forms a bottom.

- **Price outlook**: Given leverage liquidations and the possibility of trading below realized price, I am leaving the $30Ks open.
- **How I'll buy**: I see this as a cycle-bottom zone and will buy in installments with a position size I'm comfortable with. Not all at once — I'll split purchases across price levels, assuming further downside.
- **Holding plan**: I plan to hold for 2–3 years, until the next cycle peak. Historically, it took about three years from bottom to peak.
- **When I'll reassess**: If the quantum response (BIP-360, signature consensus) stalls without progress, or if a large holder sells bitcoin or a major theft occurs, I will stop adding and revisit my position size.

## Closing Thoughts

The essence of this crash is not "Bitcoin's cryptography has been broken" but uncertainty about "how many coins could be cracked someday, and whether they can be moved before then." Addresses and balances remain safe, and the risk is concentrated in coins with exposed public keys. Solutions already exist as drafts and test implementations, but activation consensus and user migration have not started yet.

At the same time, time, drawdown, valuation and sentiment all overlap with past cycle-bottom zones. I won't ignore the quantum risk, but rather than trying to call the exact bottom, I'll buy in small, comfortable portions and keep checking the six signals above.

**Read more:** The nine additional figures, comparison tables, calculations and full source list that didn't fit in this post are collected in the <a href="https://docs.google.com/document/d/1qeBoA8gSaI3RvqPY57HP93Btkf-MZRqSTr18mAgXAk8/view" target="_blank" rel="noopener">detailed analysis document (Google Doc, in Korean)</a>.

---

*This post is not investment advice and reflects my personal opinion. All investment decisions and their consequences are the reader's own responsibility.*

</div>

<div class="ko-only" markdown="1">

**한 줄 요약: 이번 급락은 비트코인 장부가 뚫린 게 아니라, 공개키가 드러난 코인이 미래에 털릴 수 있다는 위험과 대응 일정의 불확실성을 시장이 할인한 결과입니다. 시간·가격·밸류 모두 과거 사이클 저점 구간과 겹치는 만큼, 저는 30K대까지 열어 두되 부담 없는 비중으로 분할매수해 다음 고점까지 보유할 계획입니다.**

상세 자료는 글 끝의 링크를 참고하세요.

## 무슨 일이 있었나: 양자 경고와 2년 최저

12월 2~3일, 미국 국가안보국(NSA)과 사이버보안·인프라보안국(CISA), 백악관 사이버국이 AI 기업들의 미공개 '발견'을 근거로 양자내성 암호(양자컴퓨터로도 풀기 어려운 암호)로의 전환을 즉시 가속하라고 권고했습니다. 즉각적이고 광범위한 위협은 아니라고 명시했지만, 애플·구글·MS·OpenAI·Anthropic 등 빅테크 8개사도 공동으로 전환을 촉구하면서 무게가 실렸습니다. 여기에 Cloudflare CEO 매튜 프린스가 RSA나 타원곡선 암호는 모두 영향을 받는다고 가정하라고 말했는데, 비트코인 서명이 바로 타원곡선 방식입니다(TIKR·Euronews, 2026.12.3).

가격은 바로 반응했습니다. 12월 3일 비트코인은 약 10% 떨어진 53,540달러로 2년 최저를 기록했고, 이후 41,000~44,000달러대까지 추가로 밀렸습니다. 2025년 10월 고점(약 12만 5천 달러) 대비 60% 이상 하락입니다(The Crypto Times, 2026.12.3).

### 수급: 레버리지 보유자가 흔들린다

- **MSTR·STRC**: MSTR은 하루 14% 하락했고, STRC 우선주는 93.95달러(액면 100달러)로 마감했습니다(StockAnalysis).
- **Strategy의 자금 배분**: 지난주 비트코인 매입(7,150만 달러)보다 STRC 매입(2억 2,710만 달러)에 세 배 넘게 썼습니다(SEC 8-K, 2026.11.30). 비트코인을 더 사기보다 우선주 가격을 방어하는 데 돈을 쓰고 있다는 뜻입니다.
- **트럼프미디어**: 비트코인 담보대출의 담보비율이 약 87%까지 올라갔습니다(BeInCrypto).

### 대응: 바이낸스는 이전을 발표하고, 전문가는 갈렸다

바이낸스는 콜드월렛을 공개키가 노출되지 않은 새 주소로 옮기겠다고 발표했고(일정 미정), 양자 보안 연구에 최소 1,000만 달러를 투자한다고 밝혔습니다(Investing.com, 2026.12.5). 노출 주소의 잔고는 약 24만 8,598 BTC입니다. 마이클 세일러는 공개적으로 시연된 공격은 없으며 비트코인은 업그레이드할 수 있다고 밝혔습니다. 반면 양자 대응 제안서 BIP-360의 공동저자 한 명은 경고 이후 보유분 일부를 매도했다고 밝혀, 전문가 사이에서도 반응이 엇갈렸습니다.

## 무엇이 위험한가: 장부가 아니라 서명

비트코인의 키는 시드 문구 → 개인키 → 공개키 → 주소 순서로 만들어지고, 이 계산은 모두 일방향입니다. 시드 문구는 무작위 숫자를 사람이 적기 쉬운 단어로 바꾼 것이고, 이를 해시 함수에 넣어 개인키를 만듭니다. 거꾸로 되돌리는 것은 기존 컴퓨터로는 사실상 불가능합니다.

<figure style="margin:1.4em 0 1.8em">
<div style="background:#fff;border:1px solid #e3e3e3;border-radius:8px;padding:12px;max-width:460px;margin:0 auto">
<svg viewBox="0 0 420 452" width="100%" role="img" aria-label="비트코인 키 생성 흐름: 시드 문구, 개인키, 공개키, 주소 순서로 일방향 계산. 공개키에서 개인키로 거슬러 올라가는 양자컴퓨터 역산 위험 표시" style="display:block;font-family:inherit">
<defs><marker id="q1g" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L10 5L0 10z" fill="#888"/></marker><marker id="q1r" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L10 5L0 10z" fill="#D85A30"/></marker></defs>
<rect x="190" y="16" width="214" height="58" rx="8" fill="#E1F5EE" stroke="#1D9E75" stroke-width="1.5"/>
<text x="297" y="41" font-size="16" font-weight="700" text-anchor="middle" fill="#1f2328">시드 문구</text>
<text x="297" y="61" font-size="14" text-anchor="middle" fill="#0F6E56">비밀</text>
<rect x="190" y="136" width="214" height="58" rx="8" fill="#E1F5EE" stroke="#1D9E75" stroke-width="1.5"/>
<text x="297" y="161" font-size="16" font-weight="700" text-anchor="middle" fill="#1f2328">개인키</text>
<text x="297" y="181" font-size="14" text-anchor="middle" fill="#0F6E56">비밀</text>
<rect x="190" y="256" width="214" height="58" rx="8" fill="#FAECE7" stroke="#D85A30" stroke-width="1.5"/>
<text x="297" y="281" font-size="16" font-weight="700" text-anchor="middle" fill="#1f2328">공개키</text>
<text x="297" y="301" font-size="14" text-anchor="middle" fill="#B0461F">출금 시 공개</text>
<rect x="190" y="376" width="214" height="58" rx="8" fill="#F2F2F2" stroke="#9A9A9A" stroke-width="1.5"/>
<text x="297" y="401" font-size="16" font-weight="700" text-anchor="middle" fill="#1f2328">주소</text>
<text x="297" y="421" font-size="14" text-anchor="middle" fill="#555">누구나 조회</text>
<line x1="297" y1="76" x2="297" y2="132" stroke="#888" stroke-width="1.6" marker-end="url(#q1g)"/>
<line x1="297" y1="196" x2="297" y2="252" stroke="#888" stroke-width="1.6" marker-end="url(#q1g)"/>
<line x1="297" y1="316" x2="297" y2="372" stroke="#888" stroke-width="1.6" marker-end="url(#q1g)"/>
<text x="307" y="109" font-size="14" fill="#666">일방향</text>
<text x="307" y="229" font-size="14" fill="#666">일방향</text>
<text x="307" y="349" font-size="14" fill="#666">일방향</text>
<path d="M186 290 C 120 280, 120 170, 182 162" fill="none" stroke="#D85A30" stroke-width="2" stroke-dasharray="6 4" marker-end="url(#q1r)"/>
<text x="128" y="218" font-size="15" font-weight="700" text-anchor="end" fill="#D85A30">양자컴퓨터로</text>
<text x="128" y="242" font-size="15" font-weight="700" text-anchor="end" fill="#D85A30">역산 위험</text>
</svg>
</div>
<figcaption style="font-size:0.85em;color:var(--text-secondary);text-align:center;margin-top:8px">그림 1. 키 생성 흐름. 모든 계산은 일방향이며, 빨간 점선이 양자컴퓨터의 공격 지점입니다.</figcaption>
</figure>

유일한 약점은 공개키에서 개인키를 역산하는 경로입니다. 양자컴퓨터의 Shor 알고리즘은 타원곡선의 수학적 구조(주기)를 이용해 이 문제를 풀 수 있습니다. 반면 주소는 공개키를 SHA-256과 RIPEMD-160으로 해시한 값이라 Shor가 쓸 구조가 없습니다. 해시는 정보를 뒤섞고 잘라내기 때문입니다. 양자컴퓨터도 Grover 알고리즘으로 제곱근 수준의 속도 향상만 얻을 뿐이어서, 160비트 주소는 여전히 약 2의 80승 연산이 필요합니다.

그렇다면 왜 처음부터 해시만으로 서명하지 않았을까요? 노드가 개인키 없이 서명을 검증하려면 개인키·공개키·서명 사이에 수학적 관계가 필요하기 때문입니다. 해시만으로 서명하는 방식(램포트, SLH-DSA)도 있지만 서명 크기가 훨씬 커서, 사토시는 작고 빠른 타원곡선을 택했습니다.

| 항목 | 장부 공개 | 양자 위험 |
|---|---|---|
| 주소, 잔고, 거래 내역 | 항상 누구나 조회 가능 | 없음 (해시와 작업증명이 보호) |
| 공개키 | 출금할 때 공개, Taproot(bc1p)와 초기 주소는 처음부터 | 있음 |
| 개인키, 시드 문구 | 절대 공개되지 않음 | 공개키가 드러나면 역산 가능 |

즉 **주소와 잔고가 누구에게나 보이는 것 자체는 문제가 아닙니다.** 은행 없이 모든 노드가 위조를 직접 검증하도록 한 의도된 설계이고, 주인은 주소로만 표시되는 가명 구조입니다. 문제는 공개키가 이미 드러난 주소입니다.

| 주소 형식 | 공개키 상태 | Q-Day 이후 |
|---|---|---|
| 1… / 3… / bc1q… (받기만 함) | 해시로 숨겨짐 | 안전 (출금 순간만 주의) |
| 같은 주소 재사용 (출금 이력 있음) | 노출 | 위험 |
| bc1p… (Taproot) | 처음부터 노출 | 위험 |
| bc1z… (BIP-360, 미활성화) | 숨김 + 양자내성 서명 확장 가능 | 안전 |

여기서 Q-Day는 양자컴퓨터가 실제로 비트코인 키를 풀 수 있게 되는 날을 말합니다. 사토시의 최초 블록 주소(약 57.73 BTC)와 바이낸스 콜드월렛도 모두 공개키가 노출된 주소입니다(mempool.space).

## 두 가지 공격 경로: 10분 싸움과 시간 제한 없는 공격

공격자는 남의 거래를 고치는 것이 아니라, 알아낸 개인키로 새 거래를 작성합니다. 그래서 수신자·금액·수수료를 모두 정할 수 있지만, 그 키로 열 수 있는 코인의 합을 넘겨 보낼 수는 없고(초과하면 노드가 거부) 장부의 과거 기록도 바뀌지 않습니다. 공격 경로는 두 가지입니다.

<figure style="margin:1.4em 0 1.8em">
<div style="background:#fff;border:1px solid #e3e3e3;border-radius:8px;padding:12px;display:flex;flex-wrap:wrap;gap:12px;justify-content:center">
<svg viewBox="0 0 300 404" role="img" aria-label="단기 노출 공격 경로: 대기열 공개, 공개키 복사, 개인키 계산 약 9~12분, 수수료 높인 가로채기, 채굴자가 해커 거래 선택" style="display:block;flex:1 1 260px;max-width:340px;font-family:inherit">
<defs><marker id="q2a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L10 5L0 10z" fill="#888"/></marker></defs>
<rect x="10" y="8" width="280" height="54" rx="8" fill="#FAECE7" stroke="#D85A30" stroke-width="1.5"/>
<text x="150" y="31" font-size="16" font-weight="700" text-anchor="middle" fill="#1f2328">단기 노출</text>
<text x="150" y="51" font-size="13" text-anchor="middle" fill="#B0461F">약 10분 안에 끝내야 함</text>
<line x1="150" y1="64" x2="150" y2="80" stroke="#888" stroke-width="1.5" marker-end="url(#q2a)"/>
<rect x="20" y="84" width="260" height="44" rx="6" fill="#F2F2F2" stroke="#9A9A9A"/>
<text x="150" y="111" font-size="14" text-anchor="middle" fill="#1f2328">① 출금 거래가 대기열에 공개</text>
<line x1="150" y1="130" x2="150" y2="146" stroke="#888" stroke-width="1.5" marker-end="url(#q2a)"/>
<rect x="20" y="150" width="260" height="44" rx="6" fill="#F2F2F2" stroke="#9A9A9A"/>
<text x="150" y="177" font-size="14" text-anchor="middle" fill="#1f2328">② 공개키 복사</text>
<line x1="150" y1="196" x2="150" y2="212" stroke="#888" stroke-width="1.5" marker-end="url(#q2a)"/>
<rect x="20" y="216" width="260" height="44" rx="6" fill="#FAECE7" stroke="#D85A30" stroke-width="1.5"/>
<text x="150" y="243" font-size="14" font-weight="700" text-anchor="middle" fill="#1f2328">③ 개인키 계산 (약 9~12분)</text>
<line x1="150" y1="262" x2="150" y2="278" stroke="#888" stroke-width="1.5" marker-end="url(#q2a)"/>
<rect x="20" y="282" width="260" height="44" rx="6" fill="#F2F2F2" stroke="#9A9A9A"/>
<text x="150" y="309" font-size="14" text-anchor="middle" fill="#1f2328">④ 수수료 높인 가로채기 거래</text>
<line x1="150" y1="328" x2="150" y2="344" stroke="#888" stroke-width="1.5" marker-end="url(#q2a)"/>
<rect x="20" y="348" width="260" height="44" rx="6" fill="#F2F2F2" stroke="#9A9A9A"/>
<text x="150" y="375" font-size="14" text-anchor="middle" fill="#1f2328">⑤ 채굴자가 해커 거래 선택</text>
</svg>
<svg viewBox="0 0 300 404" role="img" aria-label="장기 노출 공격 경로: 노출 공개키 찾기, 잔고 큰 주소 고르기, 개인키 역산, 잔고 전부 이동, 정상 서명으로 기록" style="display:block;flex:1 1 260px;max-width:340px;font-family:inherit">
<defs><marker id="q2b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L10 5L0 10z" fill="#888"/></marker></defs>
<rect x="10" y="8" width="280" height="54" rx="8" fill="#FAECE7" stroke="#D85A30" stroke-width="1.5"/>
<text x="150" y="31" font-size="16" font-weight="700" text-anchor="middle" fill="#1f2328">장기 노출</text>
<text x="150" y="51" font-size="13" text-anchor="middle" fill="#B0461F">시간 제한 없음</text>
<line x1="150" y1="64" x2="150" y2="80" stroke="#888" stroke-width="1.5" marker-end="url(#q2b)"/>
<rect x="20" y="84" width="260" height="44" rx="6" fill="#F2F2F2" stroke="#9A9A9A"/>
<text x="150" y="111" font-size="14" text-anchor="middle" fill="#1f2328">① 장부에서 노출 공개키 찾기</text>
<line x1="150" y1="130" x2="150" y2="146" stroke="#888" stroke-width="1.5" marker-end="url(#q2b)"/>
<rect x="20" y="150" width="260" height="44" rx="6" fill="#F2F2F2" stroke="#9A9A9A"/>
<text x="150" y="177" font-size="14" text-anchor="middle" fill="#1f2328">② 잔고 큰 주소 고르기</text>
<line x1="150" y1="196" x2="150" y2="212" stroke="#888" stroke-width="1.5" marker-end="url(#q2b)"/>
<rect x="20" y="216" width="260" height="44" rx="6" fill="#FAECE7" stroke="#D85A30" stroke-width="1.5"/>
<text x="150" y="243" font-size="14" font-weight="700" text-anchor="middle" fill="#1f2328">③ 개인키 역산 (며칠 걸려도 됨)</text>
<line x1="150" y1="262" x2="150" y2="278" stroke="#888" stroke-width="1.5" marker-end="url(#q2b)"/>
<rect x="20" y="282" width="260" height="44" rx="6" fill="#F2F2F2" stroke="#9A9A9A"/>
<text x="150" y="309" font-size="14" text-anchor="middle" fill="#1f2328">④ 잔고 전부 이동</text>
<line x1="150" y1="328" x2="150" y2="344" stroke="#888" stroke-width="1.5" marker-end="url(#q2b)"/>
<rect x="20" y="348" width="260" height="44" rx="6" fill="#F2F2F2" stroke="#9A9A9A"/>
<text x="150" y="375" font-size="14" text-anchor="middle" fill="#1f2328">⑤ 정상 서명으로 장부에 기록</text>
</svg>
</div>
<figcaption style="font-size:0.85em;color:var(--text-secondary);text-align:center;margin-top:8px">그림 2. 두 가지 공격 경로. 왼쪽은 다음 블록 전 약 10분 안에 끝내야 하는 시간 싸움이고, 오른쪽은 시간 제한이 없어 초기 양자컴퓨터로도 먼저 가능해지는 경로입니다.</figcaption>
</figure>

### 단기 노출: 대기열 가로채기

출금 거래를 보내면 노드가 서명을 검증할 수 있도록 공개키가 대기열에 드러납니다. 공격자는 이 공개키로 개인키를 계산한 뒤, 수수료를 더 높인 가로채기 거래를 보내 채굴자가 자기 거래를 고르게 만들어야 합니다. 다음 블록이 나오기 전, 평균 약 10분 안에 끝내야 하는 시간 싸움입니다(구글 추정 계산 시간 약 9~12분). 고성능 양자컴퓨터가 필요하고, 막는 방법은 양자내성 서명입니다.

### 장기 노출: 이미 드러난 공개키 공격

장부에 공개키가 이미 드러난 잔고는 시간 제한이 없습니다. 잔고가 큰 주소를 골라 며칠에 걸쳐 개인키를 역산한 뒤, 정상 서명으로 잔고 전부를 옮기면 됩니다. 그래서 **초기 양자컴퓨터로 먼저 가능해지는 쪽은 이 경로**입니다. 막는 방법은 Q-Day 전에 공개키가 숨겨진 새 주소로 옮기거나, 옮기지 않은 코인을 동결하는 것입니다. 바이낸스가 콜드월렛부터 옮기겠다고 발표한 이유가 여기에 있습니다.

## 언제 가능해지나: 논리 큐비트 약 1,200개

- **필요 자원**: 구글 퀀텀 AI(2026년 3월)는 물리 큐비트 50만 개 미만, 논리 큐비트(오류를 보정해 실제 계산에 쓸 수 있는 큐비트) 약 1,200개면 수 분 안에 비트코인 키를 풀 수 있다고 추정했습니다(heise). 이전 추정(약 900만 개)의 약 20분의 1입니다.
- **현재 수준**: 최고 기록은 QuEra의 논리 큐비트 96개(2026년 1월, Nature)와 IBM의 70개(2026년 7월)입니다. 필요선까지 10배 이상 남았고, 수천만 번의 연산을 오류 없이 이어 가는 능력도 필요합니다.
- **기업 로드맵**: IonQ는 2028년 1,600개, QuEra는 2028~2029년 1,000개 이상, IBM은 2029년 200개(2033년 이후 2,000개)를 목표로 합니다. 다만 과거 로드맵은 자주 지연됐습니다.

<figure style="margin:1.4em 0 1.8em">
<div style="background:#fff;border:1px solid #e3e3e3;border-radius:8px;padding:12px">
<svg viewBox="0 0 570 346" width="100%" role="img" aria-label="논리 큐비트 시연 기록과 기업 로드맵, 로그 눈금. 실제 시연은 최고 96개, 기업 목표는 2028~2033년 100~2,000개, 비트코인 해킹 필요선은 약 1,200개" style="display:block;font-family:inherit">
<text x="60" y="20" font-size="15" fill="#555">논리 큐비트 (로그 눈금)</text>
<line x1="60" y1="30" x2="540" y2="30" stroke="#eee"/><line x1="60" y1="97.5" x2="540" y2="97.5" stroke="#eee"/><line x1="60" y1="165" x2="540" y2="165" stroke="#eee"/><line x1="60" y1="232.5" x2="540" y2="232.5" stroke="#eee"/>
<line x1="60" y1="300" x2="540" y2="300" stroke="#9A9A9A"/>
<text x="52" y="34" font-size="15" text-anchor="end" fill="#666">10,000</text><text x="52" y="101.5" font-size="15" text-anchor="end" fill="#666">1,000</text><text x="52" y="169" font-size="15" text-anchor="end" fill="#666">100</text><text x="52" y="236.5" font-size="15" text-anchor="end" fill="#666">10</text><text x="52" y="304" font-size="15" text-anchor="end" fill="#666">1</text>
<g font-size="15" text-anchor="middle" fill="#666"><text x="60" y="326">2024</text><text x="113.3" y="326">2025</text><text x="166.7" y="326">2026</text><text x="220" y="326">2027</text><text x="273.3" y="326">2028</text><text x="326.7" y="326">2029</text><text x="380" y="326">2030</text><text x="433.3" y="326">2031</text><text x="486.7" y="326">2032</text><text x="540" y="326">2033</text></g>
<circle cx="400" cy="250" r="5" fill="#555"/><text x="410" y="256" font-size="16" fill="#333">실제 시연</text>
<circle cx="400" cy="274" r="5" fill="#fff" stroke="#555" stroke-width="1.8"/><text x="410" y="280" font-size="16" fill="#333">기업 목표</text>
<line x1="60" y1="92.2" x2="540" y2="92.2" stroke="#D85A30" stroke-width="1.8" stroke-dasharray="6 4"/>
<text x="64" y="62" font-size="16" font-weight="700" fill="#D85A30">비트코인 해킹</text><text x="64" y="85" font-size="16" font-weight="700" fill="#D85A30">필요선 ≈ 1,200</text>
<circle cx="108" cy="300" r="5" fill="#555"/><text x="116" y="294" font-size="16" fill="#333">구글 1</text>
<circle cx="158.7" cy="186.5" r="5" fill="#555"/><text x="151" y="206" font-size="16" text-anchor="end" fill="#333">퀀티뉴엄 48</text>
<circle cx="169.3" cy="166.2" r="5" fill="#555"/><text x="162" y="157" font-size="16" text-anchor="end" fill="#333">QuEra 96</text>
<circle cx="196" cy="175.5" r="5" fill="#555"/><text x="204" y="186" font-size="16" fill="#333">IBM 70</text>
<circle cx="273.3" cy="165" r="5" fill="#fff" stroke="#555" stroke-width="1.8"/><text x="281" y="188" font-size="16" fill="#333">구글 ~100</text>
<circle cx="273.3" cy="83.7" r="5" fill="#fff" stroke="#555" stroke-width="1.8"/><text x="283" y="80" font-size="16" fill="#333">IonQ 1,600</text>
<circle cx="326.7" cy="97.5" r="5" fill="#fff" stroke="#555" stroke-width="1.8"/><text x="326.7" y="125" font-size="16" text-anchor="middle" fill="#333">QuEra 1,000+</text>
<circle cx="326.7" cy="144.7" r="5" fill="#fff" stroke="#555" stroke-width="1.8"/><text x="335" y="149" font-size="16" fill="#333">IBM 200</text>
<circle cx="540" cy="77.2" r="5" fill="#fff" stroke="#555" stroke-width="1.8"/><text x="536" y="64" font-size="16" text-anchor="end" fill="#333">IBM 2,000</text>
</svg>
</div>
<figcaption style="font-size:0.85em;color:var(--text-secondary);text-align:center;margin-top:8px">그림 3. 논리 큐비트 시연 기록(채운 점)과 기업 로드맵(빈 점). 출처: Google Quantum AI 백서 보도(heise), Nature, IBM·IonQ·QuEra 로드맵을 바탕으로 재구성.</figcaption>
</figure>

- **전문가 설문**: 글로벌 리스크 연구소(2026년 3월) 조사에서 10년 안에 가능할 확률은 28~49%, 15년 안은 51~70%였습니다.
- **공격 비용**: 렛저 CTO는 AI가 기존 컴퓨터용 알고리즘을 찾은 경우라도 공격 비용이 탈취 가능 금액의 약 80배라고 추산했습니다(CoinNess). 다만 이는 고전적 공격 시나리오이고, Shor는 계산 구조 자체가 달라 기계가 생기면 비용이 급격히 떨어집니다.
- **AI 변수**: 지금까지 일정을 앞당긴 것은 하드웨어보다 알고리즘 개선이었습니다. AI가 필요선을 더 낮추면 2028~2029년 기업 목표만으로도 닿을 수 있습니다. 반면 방어의 병목인 사람의 합의는 AI로 빨라지지 않습니다.

종합하면 실제 공격이 가능한 양자컴퓨터는 2030년대 초중반이 중심 시나리오이고, AI가 필요 자원을 더 낮추면 2028~2030년도 꼬리위험으로 남습니다.

## 비트코인은 바뀔 수 있나

비트코인이 "절대 바뀌지 않는 코드"라는 것은 오해입니다. 실제로는 여러 번 바뀌었고, 유형에 따라 걸린 시간이 크게 달랐습니다.

| 유형 | 사례 | 걸린 시간 |
|---|---|---|
| 비상 패치 | 2010 무한 발행 버그, 2013 체인 분열, 2018 이중 지출 버그 | 몇 시간~며칠 |
| 선택형 업그레이드 | Taproot (2018 제안, 2021년 11월 활성화) | 약 3년 |
| 이해관계 충돌 | SegWit (2017, 비트코인캐시 분열) | 약 2년 |
| 사용자 이전 | SegWit·Taproot의 실제 사용 확산 | 활성화 후 수년 |

현재 나와 있는 해결책은 크게 네 가지입니다.

| 구성 요소 | 역할 | 과거 유형 | 상태 |
|---|---|---|---|
| BIP-360 (P2MR, bc1z) | 공개키를 숨기는 새 주소, 양자내성 서명의 그릇 | Taproot형 (선택) | 초안, 활성화 일정 없음 |
| 양자내성 서명 (SHRINCS, SLH-DSA 등) | 대기열 가로채기까지 막는 새 서명 | Taproot형 (선택) | SHRINCS BIP 2026년 8월 공개, Liquid에서 작동 |
| BIP-361 (동결) | 5년에 걸쳐 옛 서명을 끄고 안 옮긴 코인을 동결 | SegWit형 (논쟁) | 초안, 몰수 논란 |
| 복구 장치 | 시드 문구 증명으로 동결 코인 해제 | 미정 | 아이디어 단계 |

BIP-360은 사실상 키 경로를 뺀 Taproot라고 보면 됩니다(Safeheron). 여기서 오해하기 쉬운 부분이 **동결**입니다. 동결은 국가나 특정 회사가 하는 조치가 아닙니다. 정해진 날짜 이후 옛 서명이 붙은 거래를 무효로 보도록 **합의 규칙을 바꾸는 것**으로, 코인을 누구에게도 옮기지 않고 아무도 움직일 수 없게 만듭니다. 개발자가 제안하고 노드 운영자와 채굴자가 채택해야 하며, 합의가 깨지면 체인이 갈라질 수 있습니다(Decrypt, CoinDesk).

서명 크기도 과제입니다. 지금의 Schnorr 서명은 64바이트인데, ML-DSA는 약 3,300바이트, SLH-DSA는 약 7,900바이트, SHRINCS는 약 580바이트입니다(Cointelegraph). 결국 핵심은 **선택형 업그레이드(BIP-360, 새 서명)를 동결 논쟁과 분리해 Taproot 속도로 처리하느냐**입니다. 위기가 임박하면 과거 비상 패치처럼 몇 달로 압축될 수도 있습니다.

## 사이클 저점인가: 시간·낙폭·밸류·심리

양자 이슈와 별개로, 가격은 4년 반감기 사이클상 하락장 후반부에 있습니다. 시간, 낙폭, 밸류에이션, 심리 네 측면에서 과거 저점 구간과 비교해 봤습니다(반감기 사이클 차트는 [크립토 페이지](/crypto/) 참고).

<figure style="margin:1.4em 0 1.8em">
<div style="background:#fff;border:1px solid #e3e3e3;border-radius:8px;padding:12px">
<svg viewBox="0 0 560 384" width="100%" role="img" aria-label="사이클별 고점과 저점, 하락률: 2013년 11월 $1,127에서 2015년 1월 $172까지 -84.7%, 2017년 12월 $19,665에서 2018년 12월 $3,217까지 -83.6%, 2021년 11월 $67,617에서 2022년 11월 $15,742까지 -76.7%, 2025년 10월 $124,774에서 2026년 12월 5일 $43,042까지 -65.5% 진행 중" style="display:block;font-family:inherit">
<text x="20" y="22" font-size="15" fill="#555">고점 → 저점 하락률</text>
<line x1="20" y1="92" x2="540" y2="92" stroke="#9A9A9A"/>
<rect x="48" y="92" width="84" height="186.3" rx="3" fill="#E8E8E8" stroke="#9A9A9A"/>
<text x="90" y="56" font-size="15" font-weight="700" text-anchor="middle" fill="#1f2328">고점 $1,127</text>
<text x="90" y="78" font-size="14" text-anchor="middle" fill="#666">2013.11.30</text>
<text x="90" y="264.3" font-size="18" font-weight="700" text-anchor="middle" fill="#1f2328">-84.7%</text>
<text x="90" y="299.3" font-size="15" font-weight="700" text-anchor="middle" fill="#1f2328">저점 $172</text>
<text x="90" y="319.3" font-size="14" text-anchor="middle" fill="#666">2015.01.14</text>
<text x="90" y="350" font-size="17" text-anchor="middle" fill="#1f2328">2013→2015</text>
<text x="90" y="374" font-size="15" text-anchor="middle" fill="#666">반감기 후 26개월</text>
<rect x="173" y="92" width="84" height="183.9" rx="3" fill="#E8E8E8" stroke="#9A9A9A"/>
<text x="215" y="56" font-size="15" font-weight="700" text-anchor="middle" fill="#1f2328">고점 $19,665</text>
<text x="215" y="78" font-size="14" text-anchor="middle" fill="#666">2017.12.16</text>
<text x="215" y="261.9" font-size="18" font-weight="700" text-anchor="middle" fill="#1f2328">-83.6%</text>
<text x="215" y="296.9" font-size="15" font-weight="700" text-anchor="middle" fill="#1f2328">저점 $3,217</text>
<text x="215" y="316.9" font-size="14" text-anchor="middle" fill="#666">2018.12.15</text>
<text x="215" y="350" font-size="17" text-anchor="middle" fill="#1f2328">2017→2018</text>
<text x="215" y="374" font-size="15" text-anchor="middle" fill="#666">반감기 후 29개월</text>
<rect x="298" y="92" width="84" height="168.7" rx="3" fill="#E8E8E8" stroke="#9A9A9A"/>
<text x="340" y="56" font-size="15" font-weight="700" text-anchor="middle" fill="#1f2328">고점 $67,617</text>
<text x="340" y="78" font-size="14" text-anchor="middle" fill="#666">2021.11.09</text>
<text x="340" y="246.7" font-size="18" font-weight="700" text-anchor="middle" fill="#1f2328">-76.7%</text>
<text x="340" y="281.7" font-size="15" font-weight="700" text-anchor="middle" fill="#1f2328">저점 $15,742</text>
<text x="340" y="301.7" font-size="14" text-anchor="middle" fill="#666">2022.11.10</text>
<text x="340" y="350" font-size="17" text-anchor="middle" fill="#1f2328">2021→2022</text>
<text x="340" y="374" font-size="15" text-anchor="middle" fill="#666">반감기 후 30개월</text>
<rect x="423" y="92" width="84" height="144.1" rx="3" fill="#FAECE7" stroke="#D85A30" stroke-width="1.8" stroke-dasharray="6 3"/>
<text x="465" y="56" font-size="15" font-weight="700" text-anchor="middle" fill="#D85A30">고점 $124,774</text>
<text x="465" y="78" font-size="14" text-anchor="middle" fill="#B0461F">2025.10.07</text>
<text x="465" y="222.1" font-size="18" font-weight="700" text-anchor="middle" fill="#D85A30">-65.5%</text>
<text x="465" y="257.1" font-size="15" font-weight="700" text-anchor="middle" fill="#D85A30">저점 $43,042</text>
<text x="465" y="277.1" font-size="14" text-anchor="middle" fill="#B0461F">2026.12.05 · 진행 중</text>
<text x="465" y="350" font-size="17" font-weight="700" text-anchor="middle" fill="#D85A30">2025→현재</text>
<text x="465" y="374" font-size="15" text-anchor="middle" fill="#D85A30">반감기 후 32개월+</text>
</svg>
</div>
<figcaption style="font-size:0.85em;color:var(--text-secondary);text-align:center;margin-top:8px">그림 4. 사이클별 고점·저점 가격과 날짜, 고점 대비 하락률, 반감기 후 저점까지 기간. 현재 사이클 저점은 12월 5일까지의 최저가이며 진행 중입니다. 출처: jjanalysis.com 반감기 사이클 데이터.</figcaption>
</figure>

- **시간**: 반감기에서 저점까지 26개월 → 29개월 → 30개월로 늘어 왔고, 이번은 32개월째로 가장 늦습니다. 다음 반감기는 2028년 4월 무렵입니다.
- **낙폭**: 고점 대비 하락률은 줄어드는 추세이고, 이번은 현재까지 -66%입니다. 반면 저점이 전 사이클 고점보다 낮아진 비율(63.7%)은 과거보다 깊습니다.
- **상승 배수 축소**: 직전 저점 대비 다음 고점 배수는 564배 → 114배 → 21배 → 7.9배로 줄었습니다. 시장이 성숙하며 변동성이 작아지는 흐름입니다.
- **심리와 거래량**: 일봉 RSI가 과매도 구간 아래로 내려갔고, 급락과 함께 거래량이 크게 늘어 투매(capitulation)의 전형적인 모습을 보였습니다(TradingView).

### 유튜브 바닥 근거 검토

쉽알남 채널의 12월 4일 영상은 여섯 가지 근거로 지금을 '모아갈 자리'로 보고, 바닥 구간을 39,057~46,525달러(중심 42,628달러)로 추정했습니다. 근거별로 따져 보면 이렇습니다.

| 근거 | 영상의 주장 | 평가 |
|---|---|---|
| 실현가격 | 모든 하락장 바닥은 가격이 실현가격 아래일 때. 바닥 배수 0.42→0.56→0.69→0.75, 이번 추정 약 0.815배 | **유효.** 가장 신뢰할 지표. 단 점 4개로 외삽한 것은 근거가 약하고 실현가격 자체도 내려간다 |
| MVRV | 1 미만이 역사적 바닥권, 12/3 기준 1.011 | **유효.** 다만 실현가격과 사실상 같은 지표라 독립 근거는 아니다 |
| 반감기 타이밍 | 이전 세 사이클은 반감기 600~500일 전에 바닥, 현재 494일 전 | **부분 유효.** 방향성 참고용, 표본 3개 |
| 분기 수익률 | 반감기 2년 전 4분기 약세, 이듬해 1·2분기 회복 | **약함.** 표본이 적고 4분기는 아직 진행 중 |
| 금리 인상 유사성 | 2022년 첫 인상 후 흐름과 비슷(약 -30%) | **약함.** 금리 수준과 환경이 다르다 |

실현가격은 모든 코인이 마지막으로 움직인 가격의 평균, 즉 시장 전체의 평균 매입단가에 가깝습니다. 가격을 실현가격으로 나눈 값이 MVRV이고, 1보다 낮으면 시장 전체가 평균적으로 손실 상태라는 뜻입니다.

<figure style="margin:1.4em 0 1.8em">
<div style="background:#fff;border:1px solid #e3e3e3;border-radius:8px;padding:12px">
<svg viewBox="0 0 560 306" width="100%" role="img" aria-label="하락장 바닥의 가격 대비 실현가격 배수: 2011년 0.42, 2015년 0.56, 2018년 0.69, 2022년 0.75, 이번 사이클 추정 0.815배 약 42,600달러, 12월 3일 현재 1.01배" style="display:block;font-family:inherit">
<text x="50" y="18" font-size="15" fill="#555">하락장 바닥의 가격 ÷ 실현가격</text>
<line x1="50" y1="240" x2="540" y2="240" stroke="#eee"/><line x1="50" y1="180" x2="540" y2="180" stroke="#eee"/><line x1="50" y1="120" x2="540" y2="120" stroke="#eee"/>
<line x1="50" y1="270" x2="540" y2="270" stroke="#9A9A9A"/>
<g font-size="15" text-anchor="end" fill="#666"><text x="44" y="244">0.4</text><text x="44" y="184">0.6</text><text x="44" y="124">0.8</text><text x="44" y="64">1.0</text></g>
<line x1="50" y1="60" x2="540" y2="60" stroke="#777" stroke-width="1.4" stroke-dasharray="5 4"/>
<text x="56" y="52" font-size="16" fill="#555">실현가격 (MVRV 1)</text>
<polyline points="90,234 185,192 280,153 375,135" fill="none" stroke="#555" stroke-width="2"/>
<line x1="375" y1="135" x2="490" y2="115.5" stroke="#555" stroke-width="1.8" stroke-dasharray="5 4"/>
<circle cx="90" cy="234" r="5" fill="#555"/><circle cx="185" cy="192" r="5" fill="#555"/><circle cx="280" cy="153" r="5" fill="#555"/><circle cx="375" cy="135" r="5" fill="#555"/>
<g font-size="16" text-anchor="middle" fill="#1f2328"><text x="90" y="222">0.42배</text><text x="185" y="180">0.56배</text><text x="280" y="141">0.69배</text><text x="375" y="123">0.75배</text></g>
<circle cx="490" cy="115.5" r="5.5" fill="#fff" stroke="#555" stroke-width="2"/>
<text x="490" y="140" font-size="16" font-weight="700" text-anchor="middle" fill="#1f2328">추정 0.815배</text>
<text x="490" y="166" font-size="16" text-anchor="middle" fill="#555">약 42,600달러</text>
<circle cx="490" cy="57" r="6" fill="#D85A30"/>
<text x="490" y="40" font-size="16" font-weight="700" text-anchor="middle" fill="#D85A30">12/3 현재 1.01배</text>
<g font-size="16" text-anchor="middle" fill="#666"><text x="90" y="294">2011</text><text x="185" y="294">2015</text><text x="280" y="294">2018</text><text x="375" y="294">2022</text><text x="490" y="294">이번 사이클</text></g>
</svg>
</div>
<figcaption style="font-size:0.85em;color:var(--text-secondary);text-align:center;margin-top:8px">그림 5. 하락장 바닥의 실현가격 대비 배수와 이번 사이클 추정치. 출처: 쉽알남 유튜브(2026.12.4) 영상 수치를 바탕으로 재구성.</figcaption>
</figure>

종합하면 유효한 근거는 실현가격·MVRV(사실상 하나의 근거)와 반감기 타이밍 정도입니다. 현재 가격 41~44K는 영상의 추정 구간 안에 있습니다. 다만 영상은 이번 보안 이슈를 루나 사태 같은 일회성 사건으로 다루고 있어, **프로토콜 차원의 양자 리스크와 Strategy 등 레버리지 보유자의 수급 변화는 반영돼 있지 않습니다.** 과거 패턴상 저점에서 다음 고점까지는 약 3년(반감기 후 12~18개월)이 걸렸다는 점도 함께 고려해야 합니다.

## 시나리오와 체크리스트

| 시나리오 | 진행 | 시장 영향 |
|---|---|---|
| 순조로움 | BIP-360과 서명이 Taproot처럼 2~3년 안에 활성화, 기관 먼저 이전, 동결은 분리 논의 | 할인 해소, 회복 |
| 지연 | 동결 논쟁에 전체 일정이 묶임 | 반복 급락, 불확실성 지속 |
| 비상 | Q-Day 임박 신호에 몇 달 만에 긴급 활성화 | 단기 혼란, 버그·분열 위험 |
| 실패 (꼬리위험) | 대비 전 Q-Day, 대형 도난, 체인 분열 | 대규모 공급 충격 |

패치가 제때 이뤄져도 남는 문제는 **물량**입니다. 공개키가 노출된 코인은 약 690만 BTC(Project Eleven)에서 전체의 34% 이상(BIP-361 제안서)으로 추정됩니다. 주인이 있는 기관 물량은 활성화 후 빠르게 옮겨질 수 있지만, 사토시 물량처럼 주인 없는 코인은 동결하면 공급에서 영구히 빠지고, 동결하지 않으면 해커가 시장에 풀 수 있습니다. 일종의 마운트곡스형 공급 충격입니다. 동결 후 시드 문구 증명으로 진짜 주인만 천천히 꺼내게 하는 방식이 시장 충격을 가장 줄이는 경로라고 봅니다.

### 앞으로 볼 신호

1. BIP-360이 활성화 논의에 들어가는지, 동결 논쟁과 분리되어 진행되는지
2. 양자내성 서명 방식이 하나로 모이는지
3. 바이낸스 등 대형 기관의 이전 일정과 실제 진행
4. NSA가 언급한 발견의 실체(양자 알고리즘 개선인지, 고전적 돌파인지)
5. 논리 큐비트 실제 시연이 수백 개를 넘는지
6. Strategy의 STRC 방어와 비트코인 매입·매도 여부, 레버리지 보유자의 마진콜

## 내 투자 의견

이번 하락은 비트코인 설계의 핵심(서명)과 관련된 악재라 과거 거래소 해킹과는 결이 다릅니다. 그러나 장부의 무결성과 2,100만 개 총량은 그대로이고, 해결책과 업그레이드 경로가 존재하며, 과거에도 비트코인은 실제로 바뀌어 왔습니다. 제 생각에는 0으로 수렴할 사건이라기보다, 일정과 물량의 불확실성이 사이클 저점 구간에서 가격을 한 번 더 눌러 바닥을 만드는 계기에 가깝습니다.

- **가격 예상**: 레버리지 청산과 실현가격 하회 가능성을 감안하면 30K대까지도 열어 둡니다.
- **매수 방식**: 사이클 저점 구간으로 보고, 부담되지 않는 비중으로 나눠서 분할매수합니다. 한 번에 사지 않고, 추가 하락을 전제로 구간별로 나눕니다.
- **보유 계획**: 다음 사이클 고점이 올 때까지 2~3년 보유할 계획입니다. 과거 패턴상 저점에서 고점까지 약 3년이 걸렸습니다.
- **재점검 조건**: 양자 대응(BIP-360, 서명 합의)이 진전 없이 지연되거나, 대형 보유자의 비트코인 매도나 대형 도난이 발생하면 추가 매수를 멈추고 비중을 다시 보겠습니다.

## 맺음말

이번 급락의 본질은 "비트코인 암호가 뚫렸다"가 아니라 "언젠가 뚫릴 수 있는 코인이 얼마나 되고, 그 전에 옮길 수 있느냐"에 대한 불확실성입니다. 주소와 잔고는 여전히 안전하고, 위험은 공개키가 드러난 코인에 집중돼 있습니다. 해결책은 이미 초안과 시험 구현이 있지만, 활성화 합의와 사용자 이전은 아직 시작 전입니다.

동시에 시간·낙폭·밸류에이션·심리 모두 과거 사이클 저점 구간과 겹칩니다. 저는 양자 리스크를 무시하지 않되, 바닥을 정확히 맞히려 하기보다 부담 없는 비중으로 나눠 사고, 위의 여섯 가지 신호를 꾸준히 점검하려 합니다.

**더 자세히 보기:** 이 글에 다 담지 못한 그림 9개, 비교 표, 수치 계산과 전체 출처는 <a href="https://docs.google.com/document/d/1qeBoA8gSaI3RvqPY57HP93Btkf-MZRqSTr18mAgXAk8/view" target="_blank" rel="noopener">상세 분석 문서(구글 문서)</a>에 정리해 두었습니다.

---

*본 글은 투자 권유가 아니며 개인 의견입니다. 투자 판단과 그 결과에 대한 책임은 투자자 본인에게 있습니다.*

</div>
