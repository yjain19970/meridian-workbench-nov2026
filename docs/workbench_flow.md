# Workbench flow and sequence

These diagrams follow the current implementation. The command-line batch creates the results;
the Streamlit operator view only reads results that already exist.

## End-to-end flow

```mermaid
flowchart TD
    Start([Start batch]) --> Settings[Load settings and environment overrides]
    Settings --> Require{All four required sources present?}
    Require -- No --> Halt[Log halt and return an error]
    Require -- Yes --> Identity[Hash source files, batch date, and answer-changing rules]
    Identity --> Finished{Finished summary exists for this batch ID?}
    Finished -- Yes --> Reuse[Log rerun; reuse summary without model calls]
    Finished -- No --> Load[Load cases, notes, shipments, and inventory]
    Load --> Validate[Parse values and validate contracts]
    Validate --> Duplicates[Apply duplicate policies]
    Duplicates --> Quarantine[Write rejected rows to quarantine.csv]
    Quarantine --> Quality{Quality gate passes and rows reconcile?}
    Quality -- No --> Halt
    Quality -- Yes --> Context[Link each case to notes and order evidence]
    Context --> Rule[Apply deterministic attention rule]
    Rule --> Flagged{Needs attention and has a note?}
    Flagged -- No --> Result[Keep rule-based result; no suggestion]
    Flagged -- Yes --> AI{Suggestion mode}
    AI -- recorded --> Fixture[Read recorded response]
    AI -- live --> Cache{Successful cached response exists?}
    Cache -- Yes --> Cached[Use cached response]
    Cache -- No --> Gateway[Call model through gateway]
    Gateway --> Retry[Retry transient failures within configured limit]
    Retry --> Parse[Validate suggestion response]
    Fixture --> Parse
    Cached --> Parse
    Parse --> Suggestion[Attach labelled suggestion separately from facts]
    Suggestion --> Result
    Result --> More{More cases?}
    More -- Yes --> Context
    More -- No --> Persist[Write attention report, run report, logs, and summary]
    Persist --> Done([Batch complete])
    Reuse --> Done
    Halt --> Halted([Batch halted])

    subgraph ReadOnly["Separate read-only operator view"]
        ViewStart([Open Streamlit]) --> Password{Password gate passes?}
        Password -- No --> Closed[Keep page closed]
        Password -- Yes --> Select[Choose output folder and batch]
        Select --> Display[Read report, quarantine, and event log]
    end
```

## Batch sequence

```mermaid
sequenceDiagram
    actor Operator
    participant CLI as CLI (__main__)
    participant Config as Settings
    participant Pipeline as pipeline.run_batch
    participant Sources as Source files
    participant Intake as Loaders / reconciliation
    participant Rules as Rules / results
    participant AI as Suggestion client
    participant Gateway as Model gateway
    participant Model as Model API
    participant Output as Batch output

    Operator->>CLI: python -m meridian_workbench
    CLI->>Config: load_settings()
    Config-->>CLI: paths, batch date, rules, AI settings
    CLI->>Pipeline: run_batch(data_dir, settings)
    Pipeline->>Sources: Check required files and read bytes
    Sources-->>Pipeline: Files and stable batch inputs
    Pipeline->>Pipeline: Compute batch ID; create attempt ID
    alt Finished summary already exists
        Pipeline->>Output: Append rerun and attempt logs
        Output-->>Pipeline: Existing summary
    else New batch
        Pipeline->>Intake: run_intake()
        Intake->>Sources: Read four sources
        Sources-->>Intake: Raw rows
        Intake->>Intake: Parse, contract-check, quarantine, quality-gate, reconcile
        Intake->>Output: Write quarantine before quality gate can halt
        alt Intake gate fails
            Intake-->>Pipeline: IntakeError
            Pipeline->>Output: Log halt and attempt
            Pipeline-->>CLI: Error
            CLI-->>Operator: HALTED message (exit code 2)
        else Intake accepted
            Intake-->>Pipeline: Accepted records and ledgers
            Pipeline->>Rules: Build linked contexts; process each case
            loop For each case
                Rules->>Rules: Apply deterministic attention rule
                opt Attention needed and a note exists
                    Rules->>AI: get_suggestion(case, note)
                    alt Recorded mode
                        AI->>Output: Read fixture response
                    else Live mode, cache hit
                        AI->>Output: Read successful cached response
                    else Live mode, cache miss
                        AI->>Gateway: call(prompt)
                        Gateway->>Model: Request (retry transient failures, bounded)
                        Model-->>Gateway: Reply or model error
                        Gateway->>Output: Record metadata trace, never prompt/reply text
                        Gateway-->>AI: Reply or error
                    end
                    AI->>AI: Validate reply; abstain or mark invalid/unavailable as needed
                    opt Valid usable live reply
                        AI->>Output: Cache response
                    end
                    AI-->>Rules: Labelled suggestion, separate from rule facts
                end
                Rules-->>Pipeline: Case result
            end
            Pipeline->>Output: Write attention_report.json and run_report.json
            Pipeline->>Output: Write completion log and summary.json last
            Output-->>Pipeline: Persisted batch summary
            Pipeline-->>CLI: Summary
            CLI-->>Operator: Counts, flagged cases, and batch ID
        end
    end
```

## Operator-view sequence

```mermaid
sequenceDiagram
    actor Operator
    participant Browser as Streamlit page
    participant Gate as Password gate
    participant View as operator_view helpers
    participant Files as Existing output files

    Operator->>Browser: Open workbench page
    Browser->>Gate: Check APP_PASSWORD / local override
    alt Gate fails
        Gate-->>Operator: Show access message; stop
    else Gate passes
        Browser->>View: Pick output directory
        View->>Files: Prefer configured/real outputs; otherwise sample_output
        Files-->>View: Available batches
        View-->>Browser: Batch list
        Operator->>Browser: Select batch
        Browser->>View: Load report, quarantine, and log
        View->>Files: Read existing files only
        Files-->>View: Batch data
        View-->>Browser: Display cases, files, quarantine, and events
    end
```

## Key boundaries

- Rules in Python determine `needs_attention`; the model only suggests an interpretation of a note.
- The suggestion is stored separately from case facts. Recorded, cached, and live replies share
  response validation.
- Intake writes quarantine evidence before a quality-gate halt. A completed `summary.json` is
  written last and marks a reusable finished batch.
- The Streamlit page does not run batches or call the model; it reads existing output files.
