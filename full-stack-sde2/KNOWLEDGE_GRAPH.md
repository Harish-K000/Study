# Engineering knowledge graph
Initial map; relationships are learning paths, not claims of mastery.

```mermaid
graph TD
 JAVA[JAVA-001 JVM] --> JMM[JAVA-002 Java memory model]
 JMM --> CON[CON-001 Race conditions]
 CON --> DB[DB-001 Transaction isolation]
 HTTP[NET-001 HTTP] --> API[API-001 Idempotency]
 API --> DB
 API --> MSG[EVT-001 At-least-once delivery]
 MSG --> DS[DS-001 Eventual consistency]
 NET[NET-002 Timeouts] --> MS[MS-001 Circuit breaker]
 NET --> API
 FE[FE-001 Browser request lifecycle] --> HTTP
 HTTP --> SEC[SEC-001 Authentication and authorization]
 DB --> HLD[HLD-001 Architecture trade-offs]
 DS --> HLD
 MS --> HLD
 CON --> LLD[LLD-001 State ownership]
 LLD --> REV[REV-001 Repository review]
 HLD --> OBS[OBS-001 Observability]
 HLD --> AWS[AWS-001 Service selection]
 API --> TEST[TEST-001 Contract testing]
 SEC --> AI[AI-001 Controlled tool execution]
 TEST --> LP[Behavioral evidence]
 REV --> LP
```

Add stable concept IDs and typed relationships (prerequisite, solves, trade-off, failure mode, verified by) as studied. Link evidence to existing notes or labs. Behavioral links must not invent work history.
