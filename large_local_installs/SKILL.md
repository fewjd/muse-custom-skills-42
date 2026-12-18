# Large local installs

## Size the job before downloading

- Check free disk, available memory and GPU presence before agreeing to an install scope. Treat available memory, not total memory, as the limit on this shared machine.

- Look up the size of the smallest usable install and the size of the full catalog separately. State both totals in gigabytes before starting any bulk download.

- Check whether each large component can actually run within the available memory. Say plainly which parts would download but likely never load.

- Mention license limits that affect the user's intended use before downloading, such as non-commercial model weights.

- Recommend the smallest install that does the job the user named. Present the full catalog as an option with its total size and time estimate, and let the user choose with those numbers in hand.

- When the user asks to install everything, restate the total size, the estimated download time at the observed speed and the memory limits, then confirm once before starting. Honor the confirmed choice without arguing further.

## Install the smallest working piece first

- Download and install the smallest viable component first, before any optional bulk.

- Smoke-test that component end to end and report the result, including how long one real task took. A working lightweight version is the fallback if the bulk later stalls or is abandoned.

- Start optional bulk downloads only after the smoke test passes or the user confirms they want bulk first.

## Agree a progress contract

- Give progress as downloaded amount, total amount, percent, current speed and an estimated finish range. Never report only that a download is still running.

- Name the next proactive update time or milestone when a download will run in the background. Schedule that check with `cron.add` so the user does not need to ask whether it finished.

- Plan for interruption before starting a long download. Use resumable downloads where the tool supports them and say what happens if the machine restarts.

- Report a stall, restart or speed collapse at the promised check time with a revised estimate. Offer the lightweight fallback again at that point rather than letting the bulk run on silently.

- When the user switches to the lightweight version or says to stop, stop the bulk download, cancel its resumer and check jobs, and confirm what was kept, what partial files remain and that nothing is still running.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Offer a hosted or browser version of the tool when the local install exceeds memory limits or the download would take hours. Compare its cost and limits against the local route before downloading.

- Offer to fetch only the one component the user's named task needs and add more later on request. A short first success beats a complete catalog that arrives tomorrow.
