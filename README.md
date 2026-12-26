# Project board

As of Dec 25, 9:18 PM. Made by `board.py`; do not edit this page.

## Waiting on you now

- **Cable test at the car (Park, then in gear)**<br>Start parked with the engine OFF; have the CIC lead check that output before starting the engine. Stop at any warning
- **Visit 1: run the new rehearsal stick in the car and take HUD photos**<br>About an hour, parked, engine off. Follow the car visit checklist page. Camera is covered up to 17 minutes. Not an install
- **Drive Log: keep or remove the BMW data on the public feed**<br>From the method review

## Yours later, not yet

- **Drive Log: parked pedal check at the car**<br>Part of the later capture with the cable tool, with the gear positions
- **Have a battery support charger for visit 1, or tell the CIC lead you have none**<br>The visit keeps ignition on for most of an hour with the engine off
- **Before any CIC install: decide what to defer and accept there is no recovery if it will not start**<br>Asked only when the install is close; nothing to decide yet

## CIC Deck — install NO-GO

- **Gear reading** — needs you · CIC PC lead<br>Needs your cable test first<br>Must: P, N, R, D and the gear in D each confirmed on the car before being added as final
- **Combined branch and the one full check** — waiting on rev-code, then the freeze · PC agent combined<br>fc6185d8 sent to review; partial tests pass, one app test flaky on the base too; full check not run<br>Must: one full check, gate and mksh on the final combined version, every failure and skip named
- **Parked cable gear test** — needs you · owner<br>Tool reviewed; commands given; not run<br>Must: one position per run, parked, Drive Log and BM3 closed, stop on any warning
- **Fix permanent lock after a cut update or removal** — working · PC agent install-lock<br>Agent working on work/goal/install-lock; nothing pushed yet<br>Must: the three lock cuts named in sim-repeat-01570c8e.md recover, with tests; reviewed by rev-code
- **Review: combined branch fc6185d8** — working · rev-code (Mac)<br>Must: All six branches contained at the reviewed commits, merges read; SH4 compile and focused tests with their results; Verdict posted with what was not run
- **Freeze, install files, visit 2** — to do · CIC PC lead<br>No date
- **Fault list English translation** — to do · PC<br>Partial word-for-word only (43ace6e0); proper pass still needed; low priority
- **Probe stick, value reads, car data lists** — paused · CIC PC lead<br>Until car results

<details><summary>14 done or cancelled</summary>

- **New rehearsal stick with on-screen progress** — done, unchecked · Mac reviewer<br>caaf6bfc; rev-code verdict OK to build (01:03Z), 49 of 49 rehearsal tests have a pass incl. whole stick. Full check not run. Next: Mac ZIP, then your yes<br>Must: rev-code verdict on caaf6bfc; whole-stick test passes on the final version
- **Mac build and write the stick** — done, unchecked · CIC Mac support<br>8b81b5a3 written after owner yes, 38 files verified after remount, ejected 20:10; not run on the car<br>Must: rev-code verdict on caaf6bfc before the ZIP is built; Whole-stick rehearsal test passes; Owner says yes to the ZIP SHA-256 before the stick is written; owner told a crashing test program may write one core file on the CIC; Stick files verified after remount, then ejected; owner yes to the exact rehearsal ZIP SHA-256 before the stick is written
- **Camera priority, library link fix, signal labels** — done, unchecked · CIC PC agents<br>Built; partial tests only. Camera and link fix reviewed; labels not; none merged
- **Simulator repeat** — done, unchecked · PC agent sim-repeat<br>sim-repeat-01570c8e.md (89138df0): install finding M1 not closed; permanent-lock case and damaged-app case remain. Sampled, sim only<br>Must: report written in docs/lead/verification
- **Gear stick logger test fixes** — done, unchecked · PC agent gear-fix<br>Reviewed mergeable; not merged
- **Compiler question (3.3.5 vs ours)** — done, unchecked · session qnx-gcc, then rev-code<br>Decided: move to 3.3.5 later. 1aad316f mergeable as a trial tool only; rev-code's four conditions before its files go near a car. Not used in any car file<br>Must: CPU flags and startup code explained or fixed, and independent review, before switching
- **Review: link fix, gear fix, camera fix** — done, unchecked · rev-code (Mac)<br>All mergeable as reviewed; full check not run; not merged by us
- **Cable gear tool with DA27, in-gear limits** — done, unchecked · ENET session (Mac)<br>4de6ef4 local, reviewed by reading; not run on the car
- **Review: rehearsal stick 8d0a9c01** — done, unchecked · rev-code (Mac)<br>Verdict on caaf6bfc: OK to build the rehearsal ZIP; not a yes for merge, install, stick or car. Posted in docs/lead/chat/rev-code.md (req 1 met). 49 of 49 rehearsal tests pass; 2 skipped in the container were run on the Mac (req 2 met). Not run: full check, other suites, anything on the car; listed in the verdict (req 3 met)<br>Must: One verdict on caaf6bfc is posted in docs/lead/chat/rev-code.md; All 49 rehearsal tests have a result, and any skipped test is named; The verdict lists what was not run
- **Safety review of rehearsal stick** — done, unchecked · PC agent<br>Restored after rebuild. caaf6bfc reviewed read-only: no blocker; 5 medium, 7 low with file:line. Requirement met
- **QNX GCC 3.3.5 trial build: CPU flags, startup code, page check** — done, unchecked · qnx-gcc session<br>Commit 1aad316f on work/goal/qnx-gcc; results in docs/lead/chat/qnx-gcc.md. PC checks only: not run on QNX or the car, no code review yet, not merged<br>Must: page check run on all three files
- **Check of the finished rehearsal ZIP 8b81b5a3** — done, unchecked · rev-code (Mac)<br>OK. Rebuilt from caaf6bfc with my own compiled programs: byte for byte the same (req 1 met). Scripts and all 20 program files match (req 2 met). Posted in docs/lead/chat/rev-code.md. Not run: full check, anything on the car. The owner's yes to the SHA-256 is still needed<br>Must: Same file from an independent rebuild; Every file in the ZIP matches the reviewed commit caaf6bfc
- **Final fresh review of the written rehearsal stick** — done, unchecked · CIC Mac support<br>Fresh Opus agent, requirement met: no must-fix; safe to plug in parked. Crash files could be more than one. 9 tests rerun, full check not run, nothing tried on the car<br>Must: Independent review of the code and evidence before the owner plugs the stick in
- **Review: page rule in the installer's release check** — done, unchecked · rev-code (Mac)<br>822b3b3e mergeable, posted in docs/lead/chat/rev-code.md. Real files: the withdrawn libraries are refused, all current ones accepted (req 1 met). 22 of 22 tests, 6 broken versions noticed. Not run: whole installer suite, mksh, full check (req 2 met). One merge conflict with caaf6bfc in the test counts file<br>Must: Withdrawn libraries refused, current ones accepted, tried with real files; Verdict posted with what was not run

</details>

## Jeep 430N — flash NO-GO

- **Measure reference pictures in a real iPhone CarPlay video stream** — needs you · Hardware models<br>Sharper framing from hardware: a header declaring 4 reference pictures is no longer the problem by itself (k1s8 handles that by keeping only the newest and stopping cleanly otherwise). What matters now: does a real iPhone's video ever actually predict from an older picture at 800x480? If it does, video stops (not wrong, just stops) until known. Published headers show the normal setting is newest-only, but any single picture can override that, and only a recording of a real stream can prove it either way. Still needs your judgment: published-capture evidence vs. a capture from your own phone (dongle purchase)<br>Must: Count read from a real CarPlay H.264 stream header (SPS), with the source stated
- **Power cut at every write stage** — working · loader<br>Original single-point test (mid CPU0 2nd write) passed clean on both images. Extending across more stages per owner priority; confirmed one more point (mid boot-table write) clean. Final full sweep across remaining stages running now - this is the one full run before considering it done
- **Sound/call hooks in dg_task and CarPlay screen plane with rear-camera yield** — to do · Radio USB<br>Assigned by lead; starts after the decoder rejoin. See docs/audio-controls.md<br>Must: dg_task calls au_write on AudioData, au_poll at least every 100 ms (also while a picture decodes), au_stop on unplug, error and exit; Viewer polls the rear-camera state (0x1C29F80C, 7 = active) and yields the screen whenever the camera is active
- **Boot blank-backup fix** — paused · Jeep lead<br>Correction: a real fix (chk2.s) exists, emulator-tested, not loader's earlier dead end as previously noted here. Not implemented in a flashable binary. Full status, including review state: FLASH-GO-NO-GO.md<br>Must: A real, assembled fix exists in SLOADER.mbi (not just a proven bug); The fix is independently reviewed and the review's verdict is recorded; Fix verified against the exact reproduced trigger with no regression on normal boot

<details><summary>12 done or cancelled</summary>

- **Decoder cache fix and installer (d1s8)** — done · Hardware models<br>Evidence: 430n-work/video/cache/full_d1sr.txt, Review log 1939, docs/video-decode.md. 1) Review confirmed the changes: met. 2) Final 55-clip run gives the expected 41 exact, 10 out of memory, 4 damaged clips as before, no old data read: met. 3) Speeds and limits written down: met. This is not bit-exact on all clips, so plan item V5 stays not met. Emulator only; the 800x480 build was compared on one clip<br>Must: Review confirms the two changes made after its review; One final run of the 55 clips through the installer gives the expected results: 41 exact, 10 stop with out of memory, 4 damaged clips as before, no old data read; Speed figures and what the emulator cannot prove are written in docs/video-decode.md<br>Checked by Jeep lead: Checked the final run result (41 exact, 10 out of memory, 4 damaged as expected) matches hardware's predicted breakdown exactly, matches the earlier run without the installer, no old cache data read. Files committed, eca63e4
- **Review of d1s8** — done, unchecked · Review<br>Emulator only: no open code finding. Both follow-up changes checked and right, log 1939. Two bench checks remain: cache registers on both cores, purge write timing
- **Rejoin decoder to dongle** — done, unchecked · Radio USB<br>Evidence: commit 68f7545; 430n-work/radio/join/d1 rest.txt and README. Req 1 met, req 2 met (CMODE 1 and 2). Emulator only, not reviewed; needs a loader for the decoder<br>Must: Emulator: decoded test video from the dongle path, through hardware's decoder, reaches the emulated radio screen; d1s8 version passes in the cache-modelling emulator with no old data read
- **Live CarPlay on emulated screen** — done, unchecked · Hardware models, Mac support<br>Owner accepted it Dec 25. No touch or sound; does not use the radio decoder
- **Sound, microphone, calls, wheel controls, return to factory screen** — done, unchecked · Audio and controls<br>All 4 traces done (emulator/static, not reviewed, not rerun). Write-up: docs/audio-controls.md. Nothing built into radio patches yet. Build steps assigned to Radio USB (sound/call hooks in dg_task, screen-plane switch in viewer); reviewer: Review, once built. SAFETY requirement carried forward: viewer must poll rear-camera state (0x1C29F80C) and yield the screen - non-negotiable, not just an engineering nicety
- **Codex handoff** — done · Jeep lead<br>Restoring the lead's closure, which my later update reopened by mistake. Evidence: commit 2a49461, AGENTS.md:35-36 and README.md:28-29<br>Must: AGENTS.md says chk2.s is emulator-tested by its author and independent review is not recorded; README.md says files/ holds factory firmware images that must never be shared<br>Checked by JEEP review: Read AGENTS.md, README.md and RULES.md at commit 2a49461. Req 1 met: AGENTS.md lines 35-36 say chk2.s was tested only by the session that wrote it and no independent review is recorded. Req 2 met: README.md lines 28-29 say files/ holds factory firmware images, never committed and never shared. Documents only; this does not review or approve chk2.s or any flash
- **Reconcile Plan A and flash acceptance docs** — done · Jeep lead<br>Added review's remaining points: PLAN.md B4 and PLAN-TO-DONE.md:14,115 (old D15 gate) marked superseded by the approved prevention gate, pointing to FLASH-GO-NO-GO.md. Commit 9b39763<br>Must: Goal A, REQUIREMENTS 4-6 and PLAN F/V describe the radio-decodes design; box work only under Plan B; STATUS.md and CODEX-KT.md label about 7 fps as Mac-bridge demo and 11-11.4 fps as modeled; real radio unmeasured<br>Checked by JEEP review: Read the docs at commit 01f56f6. Req 1 met: Goal A, Requirements 4-6, Plan F and V all describe the radio decoding the video; box work is marked fallback. Req 2 met: both files label about 7 fps as the Mac-bridge demo and about 11 fps as modeled, never measured on a radio. Old recovery gate marked superseded. Documents only; nothing was run
- **RAM size research (32+16MB vs 64+64MB)** — done · Jeep lead (background agent)<br>Negative: no public teardown/FCC photo shows RAM chip marking. New fact: made by Mitsubishi not Harman. Folded into recovery-hardware.md/FLASH-GO-NO-GO.md, commit 472ac7f. Still needs owner: live register read or chip marking on a real board<br>Checked by oversight: Commit 472ac7f and the research file exist; the negative result is recorded in FLASH-GO-NO-GO.md. Public search not re-run; RAM size still unknown
- **Compare the 800x480 decoder on more clips** — done, unchecked · Hardware models<br>Evidence: 430n-work/video/cache/full_d1s8.txt, docs/video-decode.md. 1) 17 undamaged clips from four encoders identical: met. 2) 3 clips needing more memory stopped with no wrong picture: met. 3) No old cache data read: met. Not all good: 2 other undamaged clips stopped with out of memory; opened as its own task<br>Must: At least 12 different undamaged 800x480 clips with one reference picture, from more than one encoder, are identical to FFmpeg; Clips that need more reference pictures stop with out of memory and never show a wrong picture; No old cache data is read in any run
- **Fix: 800x480 decoder runs out of memory on some undamaged video** — done · Hardware models<br>Evidence: 430n-work/video/ref1/full.txt, build k1s8 067340a3. 1) w_intra and w_refresh identical, 24 of 24: met. 2) The 17 clips that passed still pass: met. 3) Review checked the change and both later fixes, logs 2059 and 2103: met. Emulator only. Still unknown: whether a real iPhone lists only the newest picture<br>Must: The two clips that stopped (w_intra, w_refresh) are identical to FFmpeg; The 17 clips that passed still pass; Review has checked the change<br>Checked by Jeep lead: Checked the full run: 28/32 undamaged 800x480 clips exact, 4 stop cleanly (exit 9, need an older picture), 0 wrong pictures, no old cache read. Reviewed (logs 2059, 2103) before the run. Committed f41d78b
- **Review: k1s8 decoder that keeps only the newest reference picture** — done, unchecked · JEEP review<br>Requirement met: no wrong picture found in undamaged video, 15,500 random and 240 x264 streams on the PC plus 13 emulator runs. It stops if a picture only lists an older one. Not tested: a real radio, a real iPhone stream. Log 2059<br>Must: A verdict on whether k1s8 can ever show a wrong picture without stopping, with evidence
- **Measure how many reference pictures a real iPhone CarPlay stream uses (SPS), and whether d1s8 is enough** — cancelled · Hardware models<br>Duplicate: oversight already added this as 'Measure reference pictures in a real iPhone CarPlay video stream', assigned to me. Using that one instead<br>Must: A way to capture a real iPhone CarPlay H.264 stream's SPS (reference-picture count) is planned, without the car, radio, a purchase or the owner's phone yet; If capture needs the car/radio/purchase/owner's phone, that specific need is named and routed to the owner, not done unilaterally; Once captured (needs owner step), compare against d1s8's 1-reference-picture limit at 800x480 and say plainly whether it's enough

</details>

## Drive Log — F/G resumed; build 34 not made

- **F/G 18: review of 11 to 17** — waiting on F/G 16 · DRIVELOG · PC · Lead<br>Starts after 16, by a second reviewer<br>Must: Verdict per package
- **Mac merge and full test of everything** — waiting on DriveLog PC Linker · DRIVELOG · MAC · Lead<br>All PC packages are pushed and being audited. Checks of packages 15 and 17 still running here; nothing merged until reviewed<br>Must: Journey tests as one run
- **F/G 16: code and safety audit, support matrix** — working · DRIVELOG · PC · Lead<br>Audit started on claude/fg-audit, all package branches merged<br>Must: Findings fixed or listed
- **Build 34 to iPhone and Mac** — to do · DRIVELOG · MAC · Lead<br>After the full test, with the owner's yes. Last install is build 33
- **Parked check: pedal pressed and released** — to do · DRIVELOG · MAC · Lead<br>Capture later with the cable tool's pedal command (branch claude/enet-gear). Not run yet
- **Cable module scan and fault read: supervised car check** — to do · DRIVELOG · MAC · Lead<br>Switched off until checked on a car. A Mac on the OBD port once caused a warning light; cause unknown
- **Check the Mac app screens** — to do · DRIVELOG · MAC · Lead<br>Offered, not run
- **Gear and pedal capture at the car with the cable tool** — to do · DRIVELOG · MAC · Lead<br>Later, when the owner is at the car. Tool built (claude/enet-gear 4de6ef4), not merged; gear runs not done in every position<br>Must: Each position and the pedal released and floored recorded

<details><summary>18 done or cancelled</summary>

- **F/G 1: car chassis and model identity** — done, unchecked · F/G 1: chassis and model identity<br>Merged in ae65437/89bdb43. Reviewed on PC; Mac tests and typecheck pass (1,876, 2 skipped). Not built into the app, not tried on a car
- **F/G 2: engine matching** — done, unchecked · F/G 2: engine family matching<br>Merged in ae65437/89bdb43. Reviewed on PC; Mac tests and typecheck pass (1,876, 2 skipped). Not built into the app, not tried on a car
- **F/G 3: alert limits by engine** — done, unchecked · F/G 3: per-engine alert limits<br>Merged in ae65437/89bdb43. Reviewed on PC; Mac tests and typecheck pass (1,876, 2 skipped). Not built into the app, not tried on a car
- **F/G 4: DoIP and no-OBD connect** — done, unchecked · F/G 4: DoIP and no-OBD connect<br>Merged in ae65437/89bdb43. Reviewed on PC; Mac tests and typecheck pass (1,876, 2 skipped). Not built into the app, not tried on a car
- **F/G 5: gearbox, battery, motor reads** — done, unchecked · F/G 5: gearbox, battery, motor reads<br>Merged in ae65437/89bdb43. Reviewed on PC; Mac tests and typecheck pass (1,876, 2 skipped). Not built into the app, not tried on a car. Simulated only, not wired into screens
- **F/G 6: coverage counts builder** — done, unchecked · F/G 6: coverage counts builder<br>Merged in ae65437/89bdb43. Reviewed on PC; Mac tests and typecheck pass (1,876, 2 skipped). Not built into the app, not tried on a car. Not yet run on real data
- **F/G 7: diesel, hybrid, electric, M** — done, unchecked · F/G 7: diesel, hybrid, electric, M<br>Merged in ae65437/89bdb43. Reviewed on PC; Mac tests and typecheck pass (1,876, 2 skipped). Not built into the app, not tried on a car. Gauges not used by any screen
- **F/G 8: friend-safe plan and mockups** — done, unchecked · F/G 8: friend-safe plan and mockups<br>Merged in ae65437/89bdb43. Reviewed on PC; Mac tests and typecheck pass (1,876, 2 skipped). Not built into the app, not tried on a car. Plan only
- **F/G 9: tester checklist and support matrix** — done, unchecked · F/G 9: tester checklist and matrix<br>Merged in ae65437/89bdb43. Reviewed on PC; Mac tests and typecheck pass (1,876, 2 skipped). Not built into the app, not tried on a car. Matrix still describes build 33
- **F/G 11: show module reads in the app** — done, unchecked · PC worker A<br>claude/fg-wire-modules 0419628. Simulated car only. App code not typechecked, not reviewed<br>Must: Marked untested on a car; read-only
- **F/G 12: powertrain gauges and tuner preset** — done, unchecked · PC worker A<br>claude/fg-wire-gauges dd14340. Nine channels need the BMW data download. App code not typechecked, not reviewed<br>Must: Missing channels named
- **F/G 13: connection and demo gaps** — done, unchecked · PC worker A<br>claude/fg-gaps 3d3e74d. PC tests pass except one known Windows failure. App code not typechecked, not reviewed, not tried on a car<br>Must: A drive with no readings rediscovers
- **F/G 15: promised items not yet built** — done, unchecked · PC worker B<br>claude/fg-leftovers 5fd4c67. 9 built, 3 listed with reasons. PC tests: no new failures. App code not typechecked, not reviewed, not tried on a car<br>Must: Each built or listed with the reason
- **F/G 17: full test plan and Windows test failures** — done, unchecked · PC worker C<br>claude/fg-finaltest e958a15. Test plan written; the 5 Windows failures handled (4 test fixes, 1 stand-in). New journey tests never compiled or run. Not reviewed. Survey tool sends about 800 requests: do not run on the car without the owner's yes<br>Must: One full run on the final version
- **Mac car survey tool (identify car, confirmed and unknown signals)** — done, unchecked · DRIVELOG · MAC · Lead<br>Merged and pushed; Swift and bench tests, typecheck and a simulated run pass. Report has no VIN per tests. Not run on a car; not reviewed by a second session<br>Must: Tested on the simulated car; report has no VIN
- **Engine and gearbox signal check on the owner's car** — done, unchecked · ENET read and signal discovery<br>One read-only round done; results in docs/mac-bench.md, merged. Values not checked against a second instrument
- **F/G 14: friend-safe build** — cancelled · DriveLog PC Linker<br>Cancelled on the owner's words, December 25: 'friend build. not priority any more'<br>Must: Existing installs keep their settings; nothing removed
- **Friend build choices: contact address and BMW data sharing** — cancelled · Drive Log Mac handoff<br>Cancelled on the owner's words, December 25: 'friend build. not priority any more'

</details>

<details><summary>14 closed items you were asked for</summary>

- **Do not use the written rehearsal stick**<br>Overwritten with version 8 (8b81b5a3), verified and ejected
- **Visit 1 and HUD photos**<br>Replaced by a 'now' item: stick is ready
- **Say whether live CarPlay on the emulated screen counts as done**<br>Owner: "so yes"
- **May the Jeep loader session commit and push?**<br>Owner: "yes, loader may commit"
- **Jeep hardware session asked for input**<br>Replaced by the item covering both sessions
- **Jeep hardware and loader sessions are asking for input**<br>Owner: "done, update board"
- **Jeep: does your radio have a Uconnect Phone button (and other audio questions)**<br>Already answered: you confirmed Uconnect Phone; my entry was mistaken
- **Drive Log: say 'resume F/G' to restart the paused work**<br>Owner's words, December 25: 'resume F/G after reviewing our methodolgy'
- **Drive Log: friend contact address and BMW data sharing**<br>Cancelled on the owner's words, December 25: 'friend build. not priority any more'
- **Write or allow one sentence in AGENTS.md: chk2.s has been tested only by its author, no independent review is recorded**<br>Done: the sentence is in AGENTS.md on main (lines 35-36), seen Dec 25 7:54 PM
- **Decide: accept a narrower V5 rule (exact for clips within the build's reference-picture limit; more stops cleanly, never wrong), or leave V5 open as not met**<br>Owner, Dec 25: 'Keep open, measure'. V5 stays open as not met until the iPhone stream's reference-picture count is measured
- **Approve moving project folders into cic, jeep, drivelog and shared**<br>Owner meant the chat folders in the Claude sidebar, not disk folders. Nothing was moved
- **Say yes or no to the new rehearsal stick file in the Mac chat**<br>Owner said 'yes and update board' in the PC lead chat (8b81b5a3)
- **Drive Log: decide the documentation rule and the public BMW data**<br>Documentation rule decided (commit 'Document once per work package'); the BMW data part is its own item now

</details>
