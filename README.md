# OpenCare Assist

A free, multilingual, browser-based prototype of everyday accessibility and care tools for people with intellectual disabilities and their caregivers.

## What it does

- A picture-and-text communication board covering 12 everyday needs and feelings; selected phrases can be spoken using an installed local speech-synthesis voice.
- A visual daily routine with editable activities, times and completion checkboxes.
- A simple observation journal with mood choices and optional notes.
- English, Czech and Slovak interface translations.
- Optional browser-local persistence (disabled by default), JSON export and a data reset.

## Run locally

Download this repository and open `index.html` in a recent browser. No build step, dependencies, account, API key or backend is required. For more consistent browser storage behavior, serve the repository locally:

```sh
python3 -m http.server 8000
```

Open http://localhost:8000. You can also host the repository using GitHub Pages (Settings → Pages → deploy from the main branch and root directory).

## Privacy and limitations

There are no app-level analytics, external assets or backend requests. Speech is restricted to voices the browser reports as local; availability and platform behavior vary. A hosting provider can log normal page requests. With persistence disabled, care data is held in memory and lost on refresh. Enabling persistence writes unencrypted data to this browser's local storage; avoid sensitive or identifying information, especially on shared devices. Exported JSON is not encrypted. This prototype does not provide synchronization, secure clinical records, an emergency alert service or medical advice.

The board is not a replacement for individualized augmentative and alternative communication (AAC). The icons are system emoji and may vary by platform; test them with intended users. No clinical validation, formal accessibility audit, usage metrics or adoption claims are made.

## Development status

**v0.1.0 — early prototype.** This project is seeking feedback from caregivers, accessibility specialists and people who use communication supports. The next goals are configurable communication cards, improved visual schedules, accessible pictogram alternatives and an independent accessibility review.

## Contributing

Issues and pull requests are welcome. Read [CONTRIBUTING.md](CONTRIBUTING.md) and do not post identifiable care information. Run the browser smoke test described in `tests/README.md` before submitting changes.

## License

MIT. See [LICENSE](LICENSE).
