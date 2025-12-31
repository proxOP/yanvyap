# yanvyap
A compliance-first, AI-driven trading agent that analyzes publicly available news, policy announcements, and macro events to generate explainable, event-based trading decisions. Built with a modular multi-agent architecture, strict risk controls, and broker-based execution—without insider data, HFT, or fund custody.

## AI-Driven Public Information Trading Agent

**Author:** Prateek Kumar  
**Version:** v0.1 (Draft)  
**Status:** Internal / Concept  
**Last Updated:** 2025  

---

## 1. Product Overview

The AI-Driven Public Information Trading Agent is a persistent, automated trading system designed to analyze **publicly available information** such as news, government announcements, policy decisions, and expert commentary to make discretionary stock trading decisions.

The system mimics **human-style macro and event-driven trading**, enhanced by AI agents capable of faster information processing, correlation, and execution—while strictly adhering to legal and ethical boundaries.

The system explicitly avoids:
- Insider or non-public information
- Market manipulation techniques
- High-frequency or latency arbitrage trading
- Custodial handling of user funds

---

## 2. Problem Statement

Retail traders are consistently disadvantaged due to:
- Delayed access to breaking policy and political news
- Inability to continuously monitor multiple information sources
- Difficulty correlating political decisions with sector- or company-level impact
- Emotional and inconsistent decision-making

While such information is publicly available, **speed, synthesis, and reasoning** are the limiting factors.  
This system addresses those limitations using AI-driven continuous monitoring and structured reasoning.

---

## 3. Product Objectives

### Primary Objectives
- Continuously ingest public information 24/7
- Detect policy, political, and macroeconomic events
- Correlate events to affected sectors and companies
- Execute trades via broker APIs under strict controls
- Maintain transparency, explainability, and auditability

### Secondary Objectives
- Reduce reaction latency to public events
- Minimize emotional bias in trading
- Enable scalable, modular agent architecture
- Ensure regulatory compliance by design

---

## 4. Product Scope

### In-Scope
- Public news ingestion and analysis
- Government and policy announcement tracking
- Public social media monitoring (e.g., X posts)
- Event-driven discretionary trading
- Broker API-based execution
- Risk and compliance enforcement

### Out-of-Scope
- Insider trading or leaked information
- Private chats, tip-offs, or paid signals
- High-frequency trading (HFT)
- Market-making or arbitrage strategies
- Fund pooling or custodial wallets
- Guaranteed profit mechanisms

---

## 5. Target Users

### Primary Users
- Retail traders seeking automated, event-driven strategies
- Technically aware users comfortable with API-based trading

### Secondary Users
- Analysts experimenting with AI-assisted discretionary trading
- Developers evaluating multi-agent trading architectures

---

## 6. Data Sources

### Allowed (Public Only)
- National and regional news outlets
- Government press releases
- Parliamentary and ministry announcements
- Corporate disclosures and filings
- Public speeches and interviews
- Public social media posts
- Public analyst and expert commentary

### Disallowed
- Non-public or embargoed information
- Leaks or private communications
- Scraped private groups or forums
- Rumors without credible publication

**All data is timestamped and stored with source attribution.**

---

## 7. Political & Policy Event Analysis

The system may analyze:
- Policy decisions impacting sectors (energy, infra, defense, etc.)
- Publicly reported relationships between political figures and companies
- Public corporate ownership disclosures

### Safeguards
- Relationships must be explicitly reported by credible media
- No inferred or speculative connections
- Multi-source confirmation required
- Conservative confidence thresholds

The system reacts **only after public disclosure**, not before.

---

## 8. System Architecture

### 8.1 Multi-Agent Design

#### 1. Ingestion Agent
- Monitors public news and social platforms
- Collects and tags events by sector, urgency, and topic

#### 2. Intelligence Agent
- Extracts entities (people, companies, policies)
- Builds event → sector → company relationships
- Performs sentiment and impact scoring

#### 3. Verification Agent
- Confirms events across multiple independent sources
- Rejects low-confidence or single-source events

#### 4. Trading Reasoning Agent
- Performs human-like discretionary reasoning
- Assesses risk, upside, timing, and uncertainty
- Generates trade intent (buy/sell/hold)

#### 5. Risk & Compliance Agent
- Enforces exposure limits
- Applies cooldown periods
- Ensures regulatory constraints
- Maintains audit logs

#### 6. Execution Agent
- Connects to broker APIs
- Executes trades with safeguards
- Supports manual override and kill switch

---

## 9. Broker Integration

The system integrates with **[Zerodha](chatgpt://generic-entity?number=0)** using official APIs.

### Execution Model
- Users trade via their own broker accounts
- API keys are user-controlled
- No centralized custody of funds
- Explicit consent required for execution

---

## 10. Wallet & Capital Handling

### Allowed
- Using user’s existing broker balance
- Read-only access for analysis
- Trade execution permissions only

### Disallowed
- Centralized wallets
- Fund pooling
- Holding or transferring user capital

This aligns with **[SEBI](chatgpt://generic-entity?number=1)** regulations.

---

## 11. Functional Requirements

- Continuous public data ingestion
- Event detection and classification
- Multi-source verification
- Explainable trade reasoning
- Broker API-based execution
- User-configurable risk parameters
- Trade logging and reporting

---

## 12. Non-Functional Requirements

- High availability (24/7 operation)
- Low-latency event processing
- Secure credential storage
- Fault tolerance and retries
- Immutable audit logs

---

## 13. Risk Management

### Trading Controls
- Maximum position size limits
- Daily and weekly loss caps
- Sector exposure limits
- Cool-down after major announcements

### System Controls
- Manual override
- Emergency kill switch
- Alerting on abnormal behavior

---

## 14. Explainability & Auditing

Each trade must include:
- Triggering event summary
- Source URLs
- Reasoning chain
- Risk assessment
- Timestamped logs

This ensures legal defensibility and user trust.

---

## 15. Compliance & Legal Constraints

- Public information only
- No insider or speculative inference
- No guaranteed returns
- User-controlled capital
- Compliance with SEBI and broker TOS

---

## 16. MVP Roadmap

### Phase 1 – Paper Trading
- Limited sources
- No real capital
- Manual review optional

### Phase 2 – Controlled Live Trading
- Strict risk limits
- Limited sectors
- Automated execution

### Phase 3 – Expansion
- Multi-country support
- Advanced reasoning
- Formal compliance review

---

## 17. Success Metrics

- Event detection latency
- Correlation accuracy
- Risk-adjusted returns (informational)
- System uptime
- Compliance incidents (target: zero)

---

## 18. Known Limitations

- Dependent on media accuracy
- False positives possible
- Regulatory changes may require adaptation
- Political sensitivity requires conservative thresholds

---

## 19. Conclusion

This PRD defines a **compliance-first, AI-assisted discretionary trading system** built entirely on public information. With strong safeguards, transparent reasoning, and user-controlled execution, the system is technically feasible, legally cautious, and scalable for future expansion.

---

**End of Document**
