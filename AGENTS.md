# Linux and Bash course

## Audience and sequence

- Teach the command line and system architecture first, everyday tools and Bash scripting next, and services last. Use commands and their output to show how the system is organized. Use the GUI as a point of reference when it helps.
- Build the services block around a working web server. Introduce processes and service management, HTTP, web server configuration, and firewall rules as the project needs them.
- Use Linux Mint as the default exercise environment. Keep the introductory exercises within `~/kurs-linux` and use the learner's regular account. Use a separate VPS when an exercise needs isolation or administrator access. Give the learner `sudo` or root access on that VPS as needed.

## Lesson design

- Work top-down. Start with an observable end result, identify the mechanisms needed to reach it, and show how to use or configure each mechanism. End with the working result.
- Give each lesson a theory section, examples for independent analysis, and a task for independent practice. Aim for 85–110 minutes of total work, with a two-hour limit.
- Follow the legend in `docs/jak-pracowac-z-lekcja.md`. Use ℹ️ for information, 📘 for theory, ❗ for important details, and ✍️ for learner work. Pair each glyph with a visible text label.
- In the examples, ask the learner to predict the result, run the commands, and explain what changes when one input changes. Give the independent task a clear starting state and observable completion criteria. Place progressive hints and worked solutions in collapsible sections where useful.
- The first four lessons cover terminal and file navigation, a map of the local Linux system, starting and stopping processes, and building a report from logs with a pipeline.

## Repository and publishing

- Keep MkDocs Material configuration in `mkdocs.yml` and the course pages in `docs/`. Put lesson text and task instructions in `docs/lekcje/`.
- Keep shared definitions in `docs/glosariusz.md`. Add terms as lessons introduce them and link to their entries from the relevant lesson passages. Give the English equivalent of a Polish technical term when you first explain it and in its glossary entry.
- Store exercise inputs and starter files in `cwiczenia/<lesson-id>/` when a lesson needs them. Use the same ID for the lesson page, exercise directory, and ZIP, for example `04-potoki-i-logi`.
- Keep build tooling in `tools/`. Generate exercise ZIPs from `cwiczenia/` into `docs/do-pobrania/` before building the site. Link the relevant ZIP from its lesson page. MkDocs writes the publishable site to `site/`.
- Use `uv venv` for the local authoring environment. Keep `.venv/`, generated ZIPs, and `site/` out of Git.

## Changes and verification

- Use a prefix that reflects the purpose of each working branch, such as `dev/` for development or `fix/` for fixes.
- Create new Git worktrees under `.worktrees/` at the repository root. Keep that directory out of version control.
- Keep every commit atomic. Stage the files for one coherent change and check the staged diff before committing.
- Run `mkdocs build --strict` for site changes. When an exercise changes, check its commands against the target environment and verify that the published lesson links to the intended ZIP once the package is generated.
