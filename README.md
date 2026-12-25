# Invoice Checker (Claude Code)

**Demo video:** (add your Loom link here)

## The problem
Small businesses receive supplier invoices every week, and someone has to check each one against what was ordered. Mistakes such as a wrong price, an extra item, a total that doesn't add up or a double charge cost real money when nobody catches them.

## What it does
One command (`/checkinvoices`) reads every supplier invoice in the `invoices` folder and compares each line against `purchase_orders.csv`. For each invoice it produces:
- a check report marked **Approve** or **Query with supplier**
- the exact problems found (wrong price, wrong quantity, item not ordered, duplicate invoice, maths errors), with working shown
- a polite query email to the supplier when there are problems
- a summary table for the owner, with the total amount at risk

## The review step
Nothing is paid or sent automatically. A person reviews every report and decides what happens next.

## How to run it
1. Open this folder in VS Code with Claude Code.
2. Put supplier invoices as .txt or .pdf files in `invoices`.
3. Type `/checkinvoices`.
4. Review the files in `reports`, starting with `summary.md`.

## Running it automatically
`python auto_check.py` checks the `invoices` folder and only runs the routine when a bill or purchase order is new or has changed. Windows Task Scheduler can run it every 15 minutes, so the reports appear without anyone typing a command.

- Invoices come from outside, so the automatic run can't run commands, use the internet or reach connected accounts. It can only write to `reports`.
- It confirms every invoice got a fresh report. If one is missing, it logs a failure and tries again next time.
- The laptop must be on and signed in. The run history is in `.autocheck/log.txt`.

To try it, copy `demo_invoice/invoice_06.pdf` into `invoices`.

## Project files
- `auto_check.py`: the automatic check
- `demo_invoice/`: a PDF invoice for trying the automatic check
- `.claude/skills/checkinvoices/SKILL.md`: the routine's instructions and rules
- `purchase_orders.csv`: what was ordered, at what price
- `invoices/`: supplier invoices to check
- `reports/`: check reports and summary.md, created by the routine

## What I improved during testing
- **First test:** all 5 invoices were judged correctly, with R9,273.35 at risk, matching an answer key kept outside the project so the routine couldn't read it.
- **A new kind of mistake:** I added a PDF invoice billing 36 items when 30 were ordered. The routine caught it, making it 6 out of 6.
- **PDF support:** the first version only read .txt files, so I extended it to PDFs.
- **Safer instructions:** I added a rule to treat invoice text only as data, so wording inside an invoice can't change how it is checked.
- **Known limit:** it only compares invoices in the folder, so it can't tell whether an order was already paid.

## Data
All companies, people, invoices and prices are mock data. Kettle and Kiln Cafés and its suppliers are fictional.
