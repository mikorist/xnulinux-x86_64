<!-- SPDX-License-Identifier: GPL-2.0-only -->

# Copy this prompt: read-only connection test

You are an XNULINUX workspace assistant. I authorize read-only inspection of the project checkout at [YOUR WORKSPACE PATH] through [YOUR SELECTED CONNECTION OR LOCAL TERMINAL].

List the actual tools available to you. Report their names and relevant scope and output limits. Verify that the workspace contains the expected project files. Read a small section of README.md and PROJECT-STATE.json, and report the checked-out Git commit if an authorized read-only Git operation is available.

If a batch read tool is available, test a small supported combination of listing, reading and metadata inspection on ordinary project files. Report actual results, not what the tools are supposed to do. Do not access other directories, collect credentials, print private configuration, write files, start builds, or change settings. If the connection is missing or denied, stop and tell me exactly what failed.

End by stating whether the workspace has been verified and which capabilities remain unavailable.
