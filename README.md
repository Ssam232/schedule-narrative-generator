# Schedule Narrative Generator

Drafts schedule progress reports from Primavera P6 XER exports: a monthly narrative, or the Works Schedule Progress Report of a Schedule 13 contract. The report can be edited on the page, then downloaded as a Word (.docx) file with its charts, copied into Word or an email, or saved as Markdown.

Live app: https://schedule-narrative-generator.streamlit.app

XER files are read by JavaScript in the visitor's own browser. They are never uploaded to the server, and no AI service is used: the report is written by built-in rules from the schedule data. The page's **Privacy and how it works** link (top bar) explains this to users in plain language.

## Privacy and security

- **Nothing is uploaded.** Files are read into the browser tab's memory, analysed there and discarded when the file is removed or the page is closed. There is no server processing, account, AI service or database.
- **The page cannot connect anywhere.** `index.html` carries a Content Security Policy that lets the browser run only the page's own scripts (by hash) and blocks every network request, form submission, frame and worker. Even a damaged or malicious XER file could not send data out.
- **Schedule text is never run as code.** Every name from a file, and everything typed into the page, is escaped before display and in the Word and Markdown exports. This is tested with XER files full of script-like text.
- **No third parties.** Fonts are embedded in the page, so it loads nothing from Google or any CDN. There are no analytics, trackers, cookies or ads, and `.streamlit/config.toml` turns off Streamlit's usage statistics.
- **What stays in the browser:** settings only (the Prepared by name, light or dark mode, the report format, chosen target dates and end activity, element keywords), in local storage on that device. The page's **Clear saved settings** button removes them.
- **Password:** the Streamlit app asks for a password before showing the page. It is kept in the app's Streamlit secrets as `APP_PASSWORD` (Manage app > Settings > Secrets), never in this repository. Without it set, the app stays locked. Keep this repository private: anyone who can read it can download `index.html` and use the page without the password.
- **Hosting:** Streamlit Community Cloud serves the page and, like any web host, can see that a visit happened (for example the visitor's IP address). The offline copy of `index.html` needs no host at all.

## What the report contains

1. **Executive summary**: progress to date (earned value and activity counts), milestones achieved, risks and issues.
2. **Schedule analysis**: forecast milestone dates, float trends across every version loaded (table and chart), delays and their likely causes, critical path changes, schedule risks.
3. **Critical path analysis**: the current critical path, the longest path, near-critical activities, float consumption, delayed activities, a recovery actions table and the first 10 float paths.
4. **Modification log**: every change since the previous update (new and deleted activities, logic, durations, costs, resources, constraints, calendars, names, actual dates), each with its previous value, new value and a blank for the explanation.
5. **Earned value management**: PV, EV, SV, SV% and SPI (SPI = EV ÷ PV, SV% = SV ÷ PV), an S-curve, SPI and SV% trend charts, a monthly forecast, and reporting by bridge, by work package and by element (foundations, piers, columns, girders, deck pours, MSE walls, soil nail walls, commissioning and handover).
6. **Target date risk analysis**: every target date rated high, medium or low from its float to the target, the float trend and its driving path. Moving the **Schedule risk analysis** slider adds a Monte Carlo simulation: the remaining work is rescheduled 1,000 times with every remaining duration varying across the chosen range (up to 25% shorter and 50% longer), giving P50, P80 and P90 dates, the chance of meeting each target date, a probability chart and the activities that drive the uncertainty.
7. **Schedule requirements compliance**: CPM, logic-driven, constraints, open ends and relationships, plus the DCMA 14-point assessment.
8. **Progress this period**, 9. **Look-ahead** and 10. **Basis of the report**.

Highlighted blanks mark the places that need the scheduler's input, such as causes, explanations and recovery actions.

## Schedule 13 format

The **Report format** switch (Report details) changes the report to the Works Schedule Progress Report of a Schedule 13 contract. It is written by the same rules from the same analysis, so only the figures change from one schedule to the next. It uses the contract's terms (Works Milestones, Target Dates, Working Days, Near Critical Path Activities) and its numbering:

1. **Executive Summary**: progress, Works Milestones achieved, variances from the Baseline Works Schedule, the Draft Baseline under review, issues and risks.
2. **Update to Project Description, Schedule Integration Process**: activity counts and changes, phases (first WBS level), activities that depend on Subcontractors, vendors, third parties or the Owner, and changes to the WBS.
3. **Schedule Analysis**, items A to L: Works Milestone forecasts, forecasts against the established dates, contingency and float variance in calendar days, the float trend graph, the events of each period, Near Critical activities whose float changed by 5 Working Days or more, Near Critical Path Activities for each Target Date, the risk of delay table, the ratio of critical and near-critical task dependent activities for each Target Date, activities held on the data date, started activities whose remaining duration has not fallen, and the calendars and shifts.
4. **Critical Path Analysis**, items A to M: the critical path risk for each Target Date, a Gantt chart of the Critical and Near Critical Path Activities, progress against plan, float consumed, work more than 20 Working Days behind the Baseline or 5 behind the preceding schedule, critical path changes, new near-critical work, missed starts and finishes, provisions for Substantial Completion, the **Target Date and Critical Path Variances** table (columns I to VII, with the Works Milestones due in the next 12 weeks), delays and measures, and the longest path to each Target Date with the first ten float paths.
5. **Modification Log**: every modification with its previous and updated value, changes to the P6 scheduling options and calendars, and a blank for each discrete explanation and the Submission Register IDs.
6. **Resources**: labour hours planned, earned, spent and to complete (chart and tables), the peak labour requirement of each resource, and major equipment on Critical and Near Critical Path Activities in the period and the next 90 days.
7. **Progress Performance Management**: the S-curve, the SPI trend, the indicators, and earned value metrics for the whole project, each bridge, procurement and construction, each category of the Works and each activity.
8. **Potential Changes**, 9. **Submittal Review** and 12. **General Assumptions Update**: registers of the activities whose names refer to changes (for example "CO-04"), submittals and reviews, and weather, traffic, environmental, utility, access or permit restrictions.
10. **Progressed Key Commodities Curves** and 11. **Actual Production Rates**: material quantities planned, installed and forecast, actual rates per working hour by work type, and the rates required to meet the Target Dates.
13. **Other**, with the basis of the report.

The **Schedule 13 settings** choose the document (Works Schedule Progress Report, Recovery Works Schedule Report or Three Week Look-Ahead Schedule), the Owner's name as written in the contract, and the thresholds (5 and 20 Working Days, 12 weeks and 90 days by default). In this format the element list defaults to the categories the contract names for earned value reporting.

The **Light / Dark** switch in the top bar changes the page's colours. It starts on your system setting and remembers your choice in that browser; the Word file and copied text always use the light, printable colours.

## Inputs

- **Current update** (required), **previous update**, **baseline**, and any number of **earlier updates** for trends. Drop all the files at once and they are sorted by data date.
- **Report ends at**: once the current update is loaded, pick the activity the report runs to by typing its Activity ID or name. Its forecast leads the summary, and the critical path, longest path, float paths and risk analysis run to it. By default the report then leaves out the work that doesn't lead to that activity (the activities that follow it or aren't linked to it), and the previous update, baseline and earlier updates are cut the same way so comparisons stay like for like; untick the box to keep the whole schedule. When the chosen activity has float and isn't the last in the schedule, its driving path is reported as its critical path. Left on automatic, the report covers the whole schedule.
- Critical activities default to total float of 0 days or less and near-critical activities to 20 working days or less; both can be changed.
- Earned value uses budgeted cost when the baseline is cost loaded, otherwise budgeted labour hours, otherwise original durations.
- Bridge-level and work-package reporting use an activity code (for example "Structure" or "Work Package") when the schedule has one, otherwise WBS levels. Elements are matched by keywords in activity and WBS names, or by an activity code. All of these can be changed under **Report structure**.
- Target dates are the activities with deadline constraints (for example Finish On or Before), the report's end activity and the project Must Finish By date, or a list you choose.
- Float paths come from P6's multiple float path fields when the export has them and they end at the report's end activity; otherwise they are calculated from the activity dates and relationships.

A fictional sample bridge project (a baseline and seven monthly updates) loads on first visit so you can see the result.

## Files

- `streamlit_app.py`: serves the generator on Streamlit
- `index.html`: the generator itself (it also works when opened directly in a browser)
- `requirements.txt`: the Streamlit version the app was tested with
- `favicon.png`: browser tab icon
- `.streamlit/config.toml`: turns off Streamlit's usage statistics
- `.gitignore`: keeps a local `.streamlit/secrets.toml` (the password) out of the repository
- `OFL.txt`: licence for the fonts embedded in the page (Barlow, Barlow Semi Condensed, Carlito and IBM Plex Mono, SIL Open Font License 1.1)

## Deploy on Streamlit Community Cloud

1. Create a GitHub repository and upload these files to it.
2. Sign in at https://share.streamlit.io with GitHub and click **Create app**, then **Yup, I have an app**.
3. Choose the repository and branch, set the main file path to `streamlit_app.py`, optionally pick an app URL, and click **Deploy**.

An app deployed from a public repository can be opened by anyone with its link. From a private repository, use **Share > Make this app public** to share it.

## Updating

Replace `index.html` with a newer version and commit it. The app redeploys on its own.
