# YT Automation

This repository contains the original Antigravity master prompt and supplied production archives. It does **not** yet contain a verified unattended production or YouTube publishing pipeline.

Run `python audit_resources.py` to inspect archive hashes and compare the two Skill Suite bundles without executing archive code. The bundles differ in `SKILL.md` and `template/render.mjs`; neither is safe to discard as an exact duplicate.

The primary engine is `Roblox-Shorts-Engine-main.zip` (v4.1). Its `roblox-shorts/SKILL.md` documents setup, story, voice, scene, still, and render commands. To test it, extract the archive into a separate, ignored workspace, copy `roblox-shorts/template/` into a working directory, and run `node setup.mjs` there. Keep episode output and credentials outside Git.

The master prompt also names `roblox-style-video` and `roblox-reels-skill` for gates and QA tools. Those packages are absent from these archives. Their claimed checks cannot be scored or marked complete until equivalent checks are implemented and verified. Do not publish a video without a measured QA score of at least 85/100 and every hard gate passing.

No YouTube credentials, channel authorization, private-upload verification, or daily scheduler are configured in this repository. Publishing must remain disabled until those requirements and a complete test episode are verified.

In this Work Mode environment, engine dependencies installed, but Chromium could not launch (`socket() failed: Operation not permitted`), so rendering was not verified.