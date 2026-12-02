# Roadmap

Committed public work. Each item closes in the release that ships it.

- **R1** Add verified OTD calculation profiles for more states from current official sources, including local taxes, thresholds and transaction-specific exemptions (today: CT, MD, MI, NC, NJ, NY, TX and VA dealer purchases). Done when: `otd_calculator.py --list-states` marks a new state supported and a real calculation for it matches an itemized dealer or DMV figure.
- **R2** Add an authenticated mailbox adapter and a durable scheduler that inbox triage can use, each returning provider receipts. Done when: a real dealer reply is imported, triaged and recorded with its message ID and cursor by an unattended scheduled run.
- **R3** Extend structured inventory extraction with per-page coverage and explicit blocked or partial results across changing site layouts. Done when: a real inventory pass over at least two dealer sites records coverage per page and marks a blocked page as blocked.
- **R4** Have native speakers review the Chinese and Spanish surfaces, and stress the PDF layouts with long input. Done when: a reviewed translation change ships and a long real-length research report renders with every page inspected.
