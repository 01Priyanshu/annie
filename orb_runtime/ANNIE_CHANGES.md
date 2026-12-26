# Annie-specific behavior

This is the OpenUltron engine customized for Annie. The original authors and licenses are retained.

- Orb UI and Pilot mode; no humanoid/VRM renderer is started.
- Local female Piper speech, with Windows female speech fallback. Online speech requires explicit opt-in.
- “Annie” / “Hey Annie” wake phrases, quieter capture thresholds, longer pause allowance and no automatic follow-up window.
- Current system default microphone, periodically checked while idle.
- Spoken commands require an enrolled owner. Missing enrollment, unknown identity or an owner-check error rejects the command. Use Settings → Your voice on first launch.
- Ollama qwen3:4b-instruct by default; no cloud key is needed. Pilot can use this local model, but its reliability and speed must be tested on the target Windows device. Vision features require a vision-capable model or explicit provider setup.
- Old Annie code and local data remain available through start_annie_legacy.bat. No old credentials, histories or voiceprints are automatically transferred to this separate runtime.
