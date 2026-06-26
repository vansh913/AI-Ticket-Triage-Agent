## Todo

- [x] Implement duplicate-ticket prevention for double-click on “Analyze Ticket” in `app_ollama.py`:
  - [x] Add `st.session_state.is_processing` lock to stop second insert while analysis is running
  - [x] Normalize ticket text (`ticket.strip()`) before prompt + DB insert
  - [x] Ensure lock is reset in `finally`
- [ ] Validate by running Streamlit app and double-clicking Analyze
- [x] Add DB-level dedupe key + UNIQUE constraint to make duplicates impossible even under unexpected double-run
