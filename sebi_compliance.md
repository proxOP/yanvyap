# System Flow & SEBI Compliance Specification
## AI-Driven Public Information Trading Agent

---

## A. End-to-End System Flow

### A.1 High-Level Operational Flow

1. **Public Information Ingestion**
   - The system continuously monitors approved public data sources.
   - Sources include news outlets, government releases, public speeches, and public social media posts.
   - Each data item is stored with:
     - Source name
     - Publication timestamp
     - URL/reference
     - Content hash

2. **Event Detection & Classification**
   - Ingested data is analyzed for:
     - Policy announcements
     - Political decisions
     - Regulatory changes
     - Corporate disclosures
     - Sector-wide signals
   - Events are tagged with:
     - Sector(s)
     - Potentially affected companies
     - Confidence score

3. **Entity & Relationship Mapping**
   - Named Entity Recognition (NER) extracts:
     - Companies
     - Public officials
     - Ministries
     - Policies
   - Relationships are created **only if explicitly stated in public sources**.
   - No inferred, probabilistic, or speculative relationships are allowed.

4. **Multi-Source Verification**
   - Events must be confirmed by:
     - At least two independent credible public sources
     - Or one primary government source
   - Single-source or rumor-based events are discarded.

5. **Trading Reasoning**
   - The AI performs discretionary-style reasoning:
     - Why this event matters
     - Which sector benefits or suffers
     - Which companies are exposed
     - Risk vs reward assessment
   - The output is a **trade intent**, not an automatic order.

6. **Risk & Compliance Validation**
   - Before execution, the system checks:
     - Position size limits
     - Sector exposure limits
     - Daily loss caps
     - Cooldown rules
     - Regulatory constraints
   - If any rule fails, the trade is blocked.

7. **User Consent Check**
   - Trade execution occurs only if:
     - User has enabled auto-execution
     - API permissions are valid
     - Capital availability is confirmed
   - Otherwise, the trade is presented as a **recommendation only**.

8. **Broker Execution**
   - Orders are placed via official broker APIs (e.g. [Zerodha](chatgpt://generic-entity?number=0)).
   - No trade bypasses the broker’s risk controls.

9. **Post-Trade Logging**
   - Every trade generates:
     - Event summary
     - Reasoning trace
     - Source references
     - Risk checks passed
     - Timestamp
   - Logs are immutable and auditable.

---

## B. SEBI Compliance Framework

This system is designed to comply with regulations enforced by  
**[SEBI](chatgpt://generic-entity?number=1)**.

---

### B.1 Insider Trading Compliance (SEBI PIT Regulations)

| Requirement | Compliance Measure |
|------------|-------------------|
| No unpublished price-sensitive information (UPSI) | Only publicly available sources are used |
| Proof of public availability | Source URL + timestamp stored |
| No early access | Trades occur only after public disclosure |
| Auditability | Full reasoning and source logs |

The system **does not ingest private, leaked, or embargoed information** under any circumstances.

---

### B.2 Algorithmic Trading Compliance

| SEBI Concern | System Safeguard |
|-------------|----------------|
| Uncontrolled automation | Capital limits and kill switch |
| Excessive risk | Position sizing and loss caps |
| Lack of transparency | Explainable reasoning logs |
| System abuse | Manual override + monitoring |

The system operates as **AI-assisted discretionary trading**, not HFT or market-making.

---

### B.3 Fund Handling & Custody Rules

| SEBI Rule | System Design |
|---------|---------------|
| No unregistered fund management | Each user trades their own account |
| No pooled funds | No shared or central wallet |
| No custody of assets | Capital remains with broker |
| No guaranteed returns | Explicitly disallowed |

The platform **never touches or holds user money**.

---

### B.4 Investment Advisory Restrictions

To avoid classification as an unregistered Investment Advisor:

- No personalized financial advice
- No guaranteed outcomes
- No risk-free claims
- Trades framed as **system-generated actions**, not advice

If required, the system can operate in:
- Recommendation-only mode
- Execution-with-consent mode

---

### B.5 Market Manipulation Safeguards

The system explicitly avoids:
- Pump-and-dump behavior
- Coordinated trading signals
- Artificial volume generation
- Order book manipulation

Trade frequency, size, and timing are conservative and risk-controlled.

---

## C. Compliance-by-Design Controls

### C.1 Technical Controls
- Whitelisted data sources only
- Immutable audit logs
- Role-based agent permissions
- Continuous monitoring

### C.2 Operational Controls
- Manual override capability
- Emergency shutdown
- Compliance alerts
- Regular rule reviews

### C.3 Legal Controls
- Clear user consent flows
- Transparent disclaimers
- Trade explanation access
- No performance guarantees

---

## D. Regulatory Risk Mitigation

| Risk | Mitigation |
|----|-----------|
| Misinterpretation of public info | Multi-source verification |
| Political sensitivity | Conservative thresholds |
| Regulatory changes | Modular compliance layer |
| Broker policy changes | Broker-agnostic architecture |

---

## E. Summary

The system is designed to:
- Operate strictly on public information
- Avoid insider trading by design
- Ensure user capital safety
- Maintain full transparency and auditability
- Align with SEBI’s intent and enforcement philosophy

This makes the platform **legally cautious, technically robust, and regulator-ready**.

---

**End of System Flow & Compliance Section**
