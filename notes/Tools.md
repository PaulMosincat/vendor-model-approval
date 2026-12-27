# Project tools

[Cybersecurity stack · Weeks 9–20](Security/README.md)

## Run Merrowgate

From your clone of the repository, use PowerShell and your own Python environment. Save any local work before switching branches.

~~~powershell
git switch development
git pull --ff-only
python -m pip install -r requirements.txt
python -m flask --app app run
~~~

Open [About](http://127.0.0.1:5000/about) or use the port displayed by Flask. Leave the terminal running. Stop it with Ctrl+C. SQLite comes with Python. History is stored in `~/.merrowgate/reviews.sqlite3` by default. For a separate test database set `$env:MERROWGATE_DB = Join-Path $env:TEMP 'merrowgate-review.sqlite3'` before launching Flask. Keep this setting for the restart test.

## Development tools for Weeks 7 and 8

| Tool | When to use it |
| --- | --- |
| Python, Flask and a browser | Run [Week 7 decisions](Development/Week-07/README.md) and [Week 8 history](Development/Week-08/README.md). No AI account is needed. |
| pytest | Install separately with `python -m pip install pytest`. Run `python -m pytest -q` from the repository root. |
| Chrome, Node, Playwright and axe-core | Optional keyboard, navigation and automated accessibility checks. See [browser setup](Development/Workflow.md#browser-checks). |
| OpenSpec | Read the agreed behavior before making changes. |
| Obsidian | Open the repository's notes folder as a vault. Follow Development → Week-07 or Week-08 → README. Commit Markdown changes to share them. |
| Codex, Claude and Impeccable | Optional implementation and design reviews. Use the [weekly workflow](Development/Workflow.md) to avoid repeating work. |
| Antigravity Swarm | Optional independent checks for separate policy questions. |

## Other project tools

| Milestone | Tool | Use it for |
| --- | --- | --- |
| Independent review | [Google Antigravity](#google-antigravity--optional-independent-review) | Check one change against the shared rules. |
| Now | Obsidian | Read and edit shared handoff notes. |
| When making slides | Photopea | Crop or annotate screenshots of the three demo outcomes. |
| If recording the demo | Whisper | Generate captions locally and review them before publishing. |
| If Codex quota blocks work | OpenCode or Cline with Ollama | Finish a small coding task using a local model. |

## Google Antigravity · Optional independent review

1. Install [Antigravity](https://antigravity.google/download) on your own computer. On Windows use `winget install --id Google.Antigravity -e --source winget --scope user`.
2. Sign in with your own eligible Google account. Check the [individual free allowance](https://antigravity.google/pricing/). Skip paid trials, API keys and pay-as-you-go billing. Stop when the free quota runs out.
3. Open the local **vendor-model-approval** folder on the development branch. Open the repository root so the agent can find [AGENTS.md](../AGENTS.md) and the [shared skills](../.agents/skills/). See [Google’s workspace skill guide](https://antigravity.google/docs/skills/).
4. Start with one small review. Use only synthetic examples and keep credentials outside the repository. Check the suggested changes before committing anything. Installing the app does not connect your GitHub account or transfer work between assistants.

### Week 4 starter prompt

> Read AGENTS.md and the approval-demo-review skill. Review notes/Development/Week-04/Paul/examples.json against the Week 4 field definitions and Week 2 visibility rules. Compare T02, T03 and T04. Which records can contain counts and why? Run python -B notes/Development/Week-04/Paul/check_contract.py. Report the result and any discrepancies with file references. Do not edit, commit or push.

Expected result from the [draft contract](Development/Week-04/Paul/README.md) — T02 blocks before evaluation, T03 blocks after evaluation and T04 requests review without evaluation. Only T03 shows counts among these three. The test checks examples, not a running service.

## Obsidian · Shared notes

1. Pull the latest changes from GitHub.
2. In Obsidian, choose **Open folder as vault** and select the repo's `notes` folder.
3. Open [Handoff.md](Handoff.md). Record the goal, what changed, what you verified, and what comes next.
4. Commit and push the Markdown changes. Your partner pulls them from GitHub.

The local vault works without an Obsidian account. [Obsidian download](https://obsidian.md/download)

## Photopea · Presentation screenshots

1. Capture the approved update, the wrong-model block, and the verified update that fails the fraud threshold.
2. Open the screenshots in Photopea and crop or annotate them. Keep the **Simulated verification** label and decision reason visible.
3. Export PNGs for the slides and add a short description for each image in the presentation.

The basic browser editor works without a login. [Photopea editor](https://www.photopea.com/)

## Whisper · Captions for a recording

1. Follow the local installation instructions for Whisper and FFmpeg.
2. In the folder containing your recording, run this command with your file name.

```powershell
whisper demo.mp4 --model base --language English --output_format srt
```

3. Check the generated captions against the recording. Pay special attention to model versions, the fraud threshold, and the difference between verification and approval.
4. Load the corrected `demo.srt` into your video editor or player and check the timing.

The local release uses your computer and needs no API key. [Whisper installation and CLI](https://github.com/openai/whisper)

## OpenCode or Cline · Local coding fallback

Install **one** coding tool with Ollama when you need it. Choose a model downloaded to your machine and use the local connection at `http://127.0.0.1:11434`.

- **OpenCode** for terminal work. Follow the Ollama integration guide, then launch OpenCode from the repo folder. [OpenCode setup](https://docs.ollama.com/integrations/opencode)
- **Cline** for editor work. Open the repo in your editor and select Ollama as the provider. [Cline and Ollama setup](https://docs.cline.bot/provider-config/ollama)

Try a small issue first. Give it the relevant file and the passing test you expect. Review the diff, then run the test locally before committing.

## Upstream source folders

Git pins the source for [OpenCode](../tools/opencode) and [Whisper](../tools/whisper) as submodules. Pull the project first, then fetch the tool you need.

```powershell
git submodule update --init --depth 1 -- tools/opencode
git submodule update --init --depth 1 -- tools/whisper
```

Each command is independent. The checkout gives you the source and upstream instructions. Use the local installation instructions above to run the tool. OpenCode also needs Ollama and a local model. If Codex is out of quota, start OpenCode yourself from the project root and give it the relevant issue. Git shares the setup with your partner, while each person runs the tool on their own machine.

## Design and handoff skills

- **Impeccable:** Use `$impeccable critique` in Codex or `/impeccable critique` in Claude Code to review the wireframe. Check whether the screen clearly separates simulated verification from the approval decision.
- **Caveman:** Use `$caveman` in Codex or `/caveman` in Claude Code for short handoffs. Keep exact commands, test outcomes, and blockers.
- **Graphify:** Use the existing Codex skill for questions that span files. Install the local Graphify CLI before building or querying a graph.
- **Mermaid:** Put workflow diagrams in Markdown Mermaid blocks for GitHub to render.

Impeccable is checked in from upstream revision ba1ff6f68a9f5ac8b0ef3275214765a0ec41a83f. The skills are shared through Git. Open the repo in Codex or Claude Code after pulling.
