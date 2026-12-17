# Fieldwork in Computer Vision
CSE381 / CSE5635 · 12 standalone Python projects · Catalog selections 01–12

**Start with [the offline gallery](START-HERE.html) after extracting the whole archive.** Each card links to a 20-second GIF, the project README and the results from a real program run on a simulated input. The [Arabic submission guide](Submission_Guide_AR.pdf) explains the course documents and the [capstone proposal draft](Markroom_Capstone_Proposal.pdf) proposes one flagship. Use the [editable proposal](Markroom_Capstone_Proposal.md) to add your name, section and repository link before submitting it.

## Run all twelve
Use Python 3.12. From this extracted portfolio folder, run:

~~~bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python run_portfolio.py
~~~

In Windows Command Prompt use `.venv\Scripts\activate.bat` for the second command. On PowerShell use `.\.venv\Scripts\Activate.ps1`. First installation requires an internet connection. The CLI writes into each project's output folder, then checks results against its sample expectations. Each project can also run or be published independently from inside its folder. The GIFs and recorded results can be opened without installing Python.

## What the results mean
All bundled data were generated for this portfolio. Geometric scenes, coin illustrations, parking footage, mock paper, marker sequences, the bracketed scene and the RGGB mosaic are original synthetic fixtures. The camera matrices describe the simulated cameras. Where a reference label exists it is stored separately in sample/truth.json and is used only by the sample verifier. The tag, HDR and ISP checks use measured properties of the output. Consult each README for an independent field test. No student names, field captures or held-out real-world performance claims are included.

## Bring a real capture
Copy a project's sample folder structure into private_captures, follow its README and replace simulated data, camera settings and scene-specific coordinates. Run `python main.py --input private_captures --out output/real` from that project folder. To convert a phone clip while retaining the original resolution use `ffmpeg -i capture.mp4 -an -c:v mjpeg -q:v 4 private_captures/clip.avi` with FFmpeg installed. The checkerboard users include a calibration CLI and printable board.

## Assignment crosswalk
The capstone catalog explicitly lists **18 standalone briefs** and identifies Week 8 for proposals. It gives recommended difficulty, data and team sizes by project. The portfolio guide's opening reference to 15 projects describes course output. Neither document specifies a rule choosing 12 of the 18 or a mandatory tier mix. This collection selects six foundational and six intermediate briefs as requested. Confirm any separate LMS instructions, submission links, deadline dates and grouping rules.

| Guide milestone | Due in the guide | Lab artifacts to assemble | Relation to this bundle |
|---|---|---|---|
| Classical Vision Toolkit | Week 7 | Labs 1–4; 3–4 pieces such as lanes, from-scratch Harris, SIFT ratio-test ablation | Projects 02 and 03 illustrate related techniques. Add your original lab work and ablation. |
| Camera & Image Pipeline Suite | Weeks 8–9 | Labs 5–9; panorama, phone calibration and mini-ISP | Projects 03, 07/08/12 and 11 supply implementations. Collect a real phone calibration and include its report. |
| Deep Vision: CNN + Transfer Learning | Weeks 10–11 | Labs 10–11; CIFAR-10 models, scratch CNN and MobileNetV2 on flowers | Separate lab work. Add models, evaluation and inference example from your course work. |
| Motion & Segmentation Toolkit | Weeks 13–14 | Labs 12–13; Lucas–Kanade, background subtraction/counting and segmentation with IoU/Dice | Separate lab work. Project 07 uses edge density, and 08 uses segmentation. Add the assigned tracker, counting results and IoU/Dice table. |
| Flagship capstone demo | Week 15 | Demonstrate the selected project from its repository | Suggested project 05, Markroom. Week 8 draft proposal, printable template, review example and measured fixture evidence included. |

## GitHub and demo day
For each repository requested by your instructor, include a one-paragraph purpose, screenshot/GIF, short tested setup, one measured result, exact direct dependency versions, modular code, .gitignore and LICENSE. Add a personal reflection based on an experiment you performed. Confirm permitted AI assistance and acknowledgement wording under your course rules. Use anonymous data with permission and exclude private captures or credentials from version control.

From the folder you intend to publish, create an empty repository on your own GitHub account and substitute its actual remote URL below. Choose the repository visibility required by your course and verify that the reviewer can open it. For several independent repositories use only the intended project folder each time.

~~~bash
git init
git add .
git commit -m "Add working computer vision project and measured sample"
git branch -M main
git remote add origin YOUR_REPOSITORY_URL
git push -u origin main
~~~

After publishing, test a fresh clone, update the submission form with the link(s) and check the course deadline. The portfolio guide also suggests a short LinkedIn post as optional outreach.

## A 20-second Markroom demonstration
| Time | Show | What to say |
|---|---|---|
| 0–4s | sample/sheet03.jpg | “The camera sees a tilted answer sheet. Four square markers give us its coordinate system.” |
| 4–9s | evidence/sheet03-graded.jpg | “After rectification, every bubble is sampled at a known location.” |
| 9–14s | Q3 on the same sheet | “This response has two dark marks. The software queues it for review.” |
| 14–20s | scores.csv and results.json in evidence | “The CSV reports confirmed points. Question 3's facility excludes the unresolved response and shows the graded denominator.” |

## Reproducing the fixtures
The optional tools/generate_samples.py script deterministically recreates the original demo inputs and printables in the project folders. It overwrites the bundled sample files when explicitly run. The pipeline and sample check do not invoke the generator.

Code and original simulated fixtures are supplied under the included MIT license.

