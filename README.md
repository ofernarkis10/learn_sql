# לומדים SQL · Learn SQL on Northwind

A static website of study and practice pages in SQL for high-school students in the data track (מגמת מידע ונתונים). All pages use the **Northwind** database as it is served by [sql-practice.com](https://www.sql-practice.com/), where students run their queries in the browser.

The pages are in Hebrew (right-to-left); SQL code is left-to-right. Every query on the site was run against the site's database (`northwind.db`), and every result shown on the answer pages comes from that data.

## Viewing the site

- **Locally:** open `index.html` in any browser. No build step, server or installation is needed. The fonts load from Google Fonts; without an internet connection the pages fall back to Arial.
- **Online:** the repository can be served by GitHub Pages from the `main` branch.
- **The track:** the official site of [מגמת מידע ונתונים](https://pop.education.gov.il/tchumey_daat/data-analysis/) (Ministry of Education, the pedagogical portal) holds the curriculum documents, teaching materials and supervision updates. It is also linked from the home page of `index.html`.

`index.html` is the whole navigation of the site, in one file. It holds the list of every topic and document (the `TOPICS` data at the bottom of the file) and shows one view at a time, chosen by the part of the URL after `#`:

- `index.html` — the home page: how to work with sql-practice.com, and one card per topic.
- `index.html#<topic-id>` — one topic (for example `#practice`): its documents in order, with a short description of each, and links to the previous and next topic.
- `index.html#q=<text>` — search results: every document whose title or description contains the text. The search box at the top of every view searches as you type; it ignores niqqud, geresh/gershayim, quote marks, hyphens and underscores, and highlights the matches. It searches only the titles and descriptions, not the content of the pages.

## Working with sql-practice.com

- In the combobox in the top row of the site, choose **northwind.db**.
- The site runs **SQLite**. Use `LIMIT` instead of `TOP`, `||` to join text, `julianday(b) - julianday(a)` for the days between dates, `SUBSTR`, `IFNULL` and `date('now')`. The site adds `YEAR()`, `MONTH()`, `DAY()`, `LEN()` and `CONCAT()`, and statistical functions: `MEDIAN`, `MODE` (NULL on a tie), `STDEV` and `VARIANCE` (sample, n − 1), `LOWER_QUARTILE`, `UPPER_QUARTILE`, `SQRT`, `LOG` (natural log), `EXP`, `POWER`.
- The site shows only the result of the first statement in the editor; run each step of a two-step question on its own.
- Table and field names are lowercase with an underscore between words: `order_details`, `unit_price`.
- `order_details` has no price. The price of a line is `p.unit_price * od.quantity * (1 - od.discount)`, after `JOIN products AS p ON p.product_id = od.product_id`.
- The dates on the site are 20 years later than in the classic Northwind: the orders run from 2016-07-04 to 2018-05-06.

## Contents

| Topic | File | Description |
|---|---|---|
| Curriculum plans (תוכניות לימודים) | `curriculum-01-three-years.html` | The whole programme at a glance: a definition of the two professions (leading profession 784 and specialization 785), what each stage tries to teach (grade 10 foundations and a first full analysis, grade 11 depth plus the professional toolbox — data modelling, ETL, SQL, BI — and grade 12 working like an analyst with a client and a final project), the three assessment products, and a topic-by-topic ladder showing how every thread climbs from year to year with each topic marked as leading or specialization, the full grading structure, and the official documents |
| | `curriculum-02-grade10.html` | The grade-10 curriculum of the leading profession (מקצוע מוביל): the 270 hours of the year in six chapters (data and information foundations, AI tools, infoethics, data analysis with Excel — 85 hours, basic statistics, and the alternative assessment), the project that is 30% of the bagrut grade, its official rubric (question code 784283: a data file of at least 200 rows and 6 columns, a research question, four charts, conclusions and a visual product), the handover to grade 11, the official documents, and where each chapter is practised on this site |
| | `curriculum-03-grade10-concepts.html` | Concept key for grade 10: every concept taught in the year, by the six chapters of the curriculum — each with a plain-language explanation and a concrete teaching idea (a demo, activity or short task): data and the data cycle, the information pyramid, AI tools and prompting, infoethics and fake news, critical thinking and chart biases, every Excel function, pivot tables, mean-median-mode, and the project process from research question to presentation |
| | `curriculum-04-grade11-bagrut.html` | The grade-11 curriculum of the leading profession (5 units) and the bagrut exam it leads to: the 180 hours of the year in four chapters (data analysis principles, statistics for data analysis, the data cycle, data literacy), how the final grade is built (30% the grade-10 alternative assessment project, question code 784283 + 70% the computerized external exam, question code 784367, with open material and AI tools), the exam's two parts and nine questions with the answering rules, the official documents, and where each chapter is practised on this site |
| | `curriculum-05-grade11-concepts.html` | Concept key for grade 11, covering both professions of the year: the leading profession (data cleaning, spread measures, standard deviation, sampling and populations, the normal distribution, correlation and regression, the data cycle, data literacy) and the specialization (relational databases, keys and ERD, star schema, ETL with Power Query, SQL — SELECT, JOIN, GROUP BY, subqueries — knowledge management and the analytic report). Each concept has a plain-language explanation and a concrete teaching idea, and the SQL concepts link to the site's lessons and practice sheets |
| | `curriculum-06-alt-assessment-guide.html` | How to run the grade-10 alternative assessment (question code 784283, 30% of the bagrut): the school-level preparation the supervision requires (topic approval, ordering the question, dedicated class hours), a recommended timetable and hour split, the six rubric stages as working steps (AI research 20%, a 200x6 data file 5%, a research question 5%, four charts 25%, synthesis 20%, a visual product 25% plus an optional reflection stage), the rules for pair work, what lowers a grade, a pre-submission checklist and links to the official rubric and example projects |
| Information systems (מערכות מידע) | `infosys-01a-normalization-hands-on.html` | Lesson 1 presentation (8 slides), hands-on normalization with no formal names: the messy 10-row librarian sheet and its six problems; an intro slide on what the split looks like and why it helps; an animated field-classification walk-through that points at the sheet's columns and picks which tables to build (students, books, loans); an animated value-movement walk-through with values flying row by row into the tables (repeats flagged instead of copied); the result; and the three manual steps with a pointer to the worksheet; teacher notes |
| | `infosys-01-tables-fields-keys.html` | Lesson 2 presentation (19 slides), formal names for what was done by hand: table as entity, field, record, value; data types and four rules for a good field (atomic, consistent, not derived, clear name); `NULL`; primary key (three conditions, candidate / natural / surrogate, composite); foreign key and referential integrity; the keys of Northwind; the five formal steps from mess to tables; fact vs dimension tables, the grain and a star schema of the library data; `CREATE TABLE`, glossary, review questions; teacher notes |
| | `infosys-02-messy-data-worksheet.html` | Worksheet: a warm-up on a cafeteria products table, then three messy sheets to split into tables — after-school clubs (guided, many-to-many through registrations), pizzeria orders (an items column hiding a table, a wrong stored total, price at order time) and an inter-class football league (challenge, two foreign keys to one table); blank table templates, a full solution per exercise that opens on click, print with or without solutions |
| | `infosys-03-library-data.html` | Sample data for the librarian: school year 2025–2026, four linked tables (classes, students with a `class_id` foreign key, books with copies, 200 loans growing month by month), validated keys and copy limits; a pivot table of books × classes (also by genre or author) with the Excel and SQL ways to build it, and a rotatable 3D bar chart of loans by month and class. Data files in `data/library/` (`library.xlsx`, `library.db`, CSVs, and the generator script) |
| | `infosys-04-normalization-questions.html` | 40 multiple-choice questions on data normalization with instant feedback and an explanation per answer, in five parts: why normalize, update/insert/delete anomalies, functional dependency (partial and transitive), 1NF–3NF, and cases from the library, pizzeria, football league and Northwind (derived values, price at order time, denormalization in a star schema); a reminder box, a ✓/✗ grid with a score, and an answer key for the teacher |
| | `infosys-05-split-values-worksheet.html` | Worksheet (hands-on normalization for students who struggle to see data structurally): each exercise gives one big mixed table plus ready-made target tables, and the job is to distribute the values into the right rows, spot repeats that are not copied again, and replace names with foreign keys. A first, simple worksheet — all table and field names in Hebrew, no SQL. Question 1 is guided and shown solved — the librarian's 10-row sheet with a step-by-step solution method and a key map; then the cafeteria (warm-up), after-school clubs (many-to-many), pizzeria orders (an items column decomposed into rows) and the football league (challenge); full solution per exercise, printable with solutions |
| Northwind database | `database-01-tables.html` | Short reference: the 11 tables, field names and types only |
| | `database-02-schema.html` | Detailed reference: relationship map, keys, a description and an example value for every field, notes on the data |
| | `database-04-what-is-a-database.html` | What a database is, as a tool in its own right: complex linked data with each fact stored once (order 10248 across five tables), the schema, integrity checks (`PRIMARY KEY`, `FOREIGN KEY`, `NOT NULL`, `UNIQUE`, `CHECK`, data type) each with a failed attempt and the SQLite error, transactions, what the checks do not catch in Northwind, review questions. |
| | `database-05-data-modeling.html` | Data modelling: how to draw an ERD (entities, keys, cardinality, five steps, and an ERD of Northwind), the three relationship types with Northwind's junction tables, fact vs dimension tables and the grain, star schema and snowflake mapped onto Northwind and the Power BI model, and data lake vs relational database; tied to the bagrut exam and the final project, both of which require an ERD |
| | `database-03-presentation.html` | Presentation (18 slides): the company and its business, the 11 tables and their relationships, the naming format on sql-practice.com, the domain of every column, one order end to end, data quirks; teacher notes |
| SQL formula sheet | `formulas-01-sql-sheet.html` | Statement structure, order of execution, functions, JOIN, CASE, subqueries, SQLite vs SQL Server, common mistakes |
| Lessons (כיצד פועל מנוע SQL) | `lessons-01-foreign-keys.html` | Animated presentation on primary and foreign keys: why data is split into tables, PK and FK, what a foreign key prevents, a `JOIN` that follows the foreign key, the many-to-many link through `order_details`, and a map of all the relationships in Northwind, with review questions |
| | `lessons-02-groupby-steps.html` | Animated presentation of `GROUP BY` without `JOIN`: customers by city (`COUNT(*)`), orders by shipper (`COUNT(*)`, `SUM(freight)`), the same query filtered with `HAVING` (groups) and with `WHERE` (rows), a `WHERE` vs `HAVING` comparison and review questions |
| | `lessons-03-join-products.html` | Animated presentation: how `SELECT categories.*, products.*` with a `JOIN` builds its output row by row, then `GROUP BY` category name with `COUNT(*)` and `AVG(unit_price)`; the top 5 best-selling products with their price (`SUM`, `ORDER BY`, `LIMIT 5`) and revenue by country (`SUM(p.unit_price * od.quantity)`, sorted by revenue) with quantity and average price (a four-table `JOIN`), with review questions |
| | `lessons-04-join-groupby.html` | Animated presentation: how the engine runs one query on `orders` and `customers` step by step (nested-loop `JOIN`, `INNER` vs `LEFT JOIN`, `GROUP BY`, `HAVING`, `SELECT`, `ORDER BY`), with review questions |
| Practice | `practice-01-30-questions.html` | 30 graded questions, each on two pages (question; query, result and detailed explanation). Slides or document view |
| | `practice-02-90-questions.html` | 90 questions parallel to the 30 (three per question), same format, no subqueries |
| | `practice-03-25-questions.html` | 25 of the 90 questions, questions only, with the structure of the tables each one needs. Print-ready. **Hidden:** not listed in `index.html`; open it by its file name |
| | `practice-04-multiple-choice-40.html` | 40 multiple-choice questions with instant feedback: after a wrong pick the right answer stays hidden and pupils pick again; a button at the end shows all the right answers |
| | `practice-05-multiple-choice-40b.html` | A second set of 40 multiple-choice questions, different from the first, same format and behaviour |
| Statistics in SQL | `statistics-01-measures-regression.html` | 20 questions with full solutions: measures of center and spread, how close a distribution is to normal (Pearson skewness, the 68–95–99.7 rule), linear regression (slope, intercept, r). Uses the site's `MEDIAN`, `MODE`, `STDEV`, `VARIANCE`, `LOWER_QUARTILE`, `UPPER_QUARTILE` |
| Data Analyst training (הכשרת Data Analyst) | `analyst-01-guide.html` | The main guide of the opening module: what a Data Analyst does, the organization and its needs, the process map, understanding the request, framing the question (5W1H, SMART, issue tree, 5 Whys), knowing the data, basic terms, trainer checklist |
| | `analyst-02-module-2.html` | Module 2, the role in a wider context (from the מגמת מידע ונתונים site): the data cycle (data, information, knowledge), data culture and data literacy, info-ethics, translating results for the organization (data storytelling), analysts outside business, the role in the age of AI; trainer checklist |
| | `analyst-03-presentation.html` | Presentation (32 slides) of the main guide, with questions to the class at the end |
| | `analyst-04-role.html` | Part 1 in depth: the role, fields, related roles (incl. systems analyst), kinds of work, stakeholders, a full case, skills, myths, AI, career path |
| | `analyst-05-role-exercises.html` | Part 1 exercises (5), solutions in collapsible blocks |
| | `analyst-06-organization-need.html` | Part 2 in depth: the analyst as a service to role holders, from request to need, decision levels, role cards, analyst vs systems analyst, service models, priorities |
| | `analyst-07-organization-exercises.html` | Part 2 exercises (8), solutions in collapsible blocks |
| | `analyst-08-northwind-organization.html` | Northwind as an example organization: org chart, a card per role holder with the tables and fields they use, one order end to end. Roles not in `employees` are marked as added for the demonstration |
| | `analyst-09-northwind-presentation.html` | Presentation (18 slides) of the Northwind organization and its role holders |
| | `analyst-10-process.html` | Part 3 in depth: the six steps of the analysis process, where the time goes, going back a step, a full Northwind case (late shipments by shipper), explained without SQL, tools per step, the process in the final project |
| | `analyst-11-process-exercises.html` | Part 3 exercises (6), solutions in collapsible blocks |
| | `analyst-12-request.html` | Part 4 in depth: why requests are vague, kinds of requests, the four clarifying questions, agreeing on terms, a sample clarifying conversation, a written request summary, requests that cannot be met |
| | `analyst-13-request-exercises.html` | Part 4 exercises (6), solutions in collapsible blocks |
| | `analyst-14-question.html` | Part 5 in depth: what makes a good analysis question, 5W1H and SMART with before and after examples, comparisons, issue tree, 5 Whys, which tool when, from a business question to a research question |
| | `analyst-15-question-exercises.html` | Part 5 exercises (6), solutions in collapsible blocks |
| | `analyst-16-data.html` | Part 6 in depth: granularity of each Northwind table, data dictionary, source and range, data types, common quality issues, profiling, what to do with each issue and a decision log, who to ask |
| | `analyst-17-data-exercises.html` | Part 6 exercises (6), solutions in collapsible blocks |
| | `analyst-18-terms.html` | Part 7 in depth: four kinds of analysis, metrics and KPIs, mean, median and mode, spread, correlation vs causation, percent vs percentage points, fair comparison, samples and biases, outliers, glossary |
| | `analyst-19-terms-exercises.html` | Part 7 exercises (6), solutions in collapsible blocks |
| | `analyst-20-opening-exercise.html` | Summary exercise of the opening module: from a vague request to a SMART question, and data-quality issues in a sample table |
| Data analysis (ניתוח נתונים) | `analysis-01-research-questions.html` | 18 research questions for a project: hypothesis, variables, tables, a query that collects the data, analysis steps; data limitations and a proposal form. No results |
| | `analysis-02-research-presentation.html` | Presentation (40 slides) with the answers: for each research question the SQL that computes the statistics, the result from the site and the conclusion |
| Data presentation: road accidents (הצגת נתונים - תאונות דרכים) | `charts-01-accidents.html`, `data/accidents-2020-2024.csv` | One research question (time of an accident vs number of accidents) shown in 11 different charts on 49,941 real CBS road accidents 2020–2024, plus 7 more analyses in charts 12–18 (severity trend by year, weather, holidays, speed limit, districts, street lighting at night with a control for road type, and accident rates per vehicle and per km travelled using the yearly supporting file data/vehicles-per-year.csv); no exercises are left for pupils: by year, month, season, weekday, hour, a weekday × hour heat map, day/night severity, darkness by month, fatal share by hour and a 3D surface (month × hour). For each chart: what it asks, what it shows and how to build it in Excel. Uses Chart.js and Plotly from a CDN. The CSV is a 16-column Hebrew version of the CBS public-use file |
| | `charts-02-severity-time.html` | The main file joined to the supporting file on accident type (SQL JOIN): is the type-based severity code (1–4) related to the time of the accident? 13 charts (validation of the scale, by hour, day/night, weekday, month, year with a regression line, weekday × hour heat map, expected vs actual severity regression over 24 hours and over 7 weekdays, the same type at different hours, single-vehicle crashes by day and night, speed limit vs severity at aggregate and individual level); no exercises are left for pupils, the analyses are done in the page and a table of correlations at aggregate and individual level |
| | `charts-03-weather.html` | The main file joined to the derived weather file on accident number: reliability of police reports (rain vs road surface cross-tab), non-random missing data, rain and wet roads by month and hour, severity in rain with a control for road type and speed limit, accident types in rain, daylight vs darkness, rain and darkness together, street lighting at night with a control for road type, and groups too small to conclude from; summary table of all relationships |
| | `charts-04-example-proposal.html` | A complete example proposal following the guide, on real CBS data: client and analytic goal, the 2020–2024 road accidents file as the main file, the CBS localities file with the 2019 socio-economic index and 2020 peripherality index as the supporting file, the locality-code key tested on all rows (99.9% match), 5 research questions with 4 planned charts each, dashboard plan, checklist, and the original source files under `data/sources/` |
| | `charts-05-vehicles-data-decision.html` | Decision record for the example project: why vehicle counts and kilometres travelled were added (the fatal share nearly doubled), the vehicle-safety hypothesis and how it was tested, four data sources considered and why CBS yearly vehicles and km were chosen, where each number came from, the results relative to travel, lessons on the process, and limitations |
| | `charts-06-powerbi-build.html` | Step-by-step instructions for building the example project's Power BI file: Folder load of the yearly accident files, code translation by merging the CBS dictionary, Power Query custom columns, the localities table with the socio-economic and periphery indices (two-step merge for regional councils), model relationships, 8 DAX measures with check values, and 8 report pages with 4 visuals per research question |
| | `charts-07-powerbi-pages.html` | Presentation (11 slides) with a drawn Power BI Desktop window for each dashboard page, using the real aggregates: model, measures, opening, client, the five research questions and summary; teacher notes say how each visual is built |
| | `charts-08-project-document.html` | Companion document for the example project, following the Ministry of Education structure for the written work: cover, table of contents with page numbers, background and goal, data documentation (sources, ERD, metadata, value distributions before cleaning), data cleaning and preparation, analysis summary per research question, summary and sources; prints to A4 in David 12 |
| | `charts-09-downloads.html`, `powerbi/Road_Accidents.pbix`, `powerbi/road-accidents.zip`, `powerbi/road-accidents-data.zip` | Downloads: the ready Power BI file, the Power BI project in the legacy format (for older versions), and all CBS data files in the folder layout the dashboard expects |
| | `תיעוד פרויקט עם AI.html`, `data/accident-type-severity.csv` | Work log of the AI session that built this group: data source and processing, the accident-type severity scale (supporting file keyed on accident type) and every step by date and time |
| Power BI for pupils (Power BI לתלמידים) | `powerbi-01-intro.html` | The Power BI screen and its three views, how it differs from Excel and SQL, the 8 tables and their relationships, and what differs from sql-practice.com (the line price is in `order_details`, dates are real dates); first steps |
| | `powerbi-02-lesson1-worksheet.html` | Lesson 1 worksheet (8 tasks): pages of linked tables (customers and orders, a three-table chain), cross-filtering, a page filter and slicers; shippers and countries; categories, products and order lines with a country slicer. Each task: what to build, how, and what to try. No SQL |
| | `powerbi-03-lesson2-worksheet.html` | Lesson 2 worksheet (17 tasks): cards, tables, column, bar, line, donut and matrix visuals from the existing columns only, with Sum/Average/Count, Top N, the date hierarchy, a slicer and a summary page |
| | `powerbi-04-data-prep.html` | Lesson 3, data preparation: Power Query columns (line total, order value by merge and aggregate, shipping days and lateness, sales per product, customer and employee), DAX columns (quartile, Pareto rank) and measures (`Sales`, `Orders`, `Avg order value` …), with checks |
| | `powerbi-05-lesson4-worksheet.html` | Lesson 4 worksheet (16 tasks) with the calculated columns and measures: sales by category, year, month, customer, country, employee and product, discounts, shipping time and lateness, groups, and a dashboard with slicers |
| | `powerbi-06-research-questions.html` | Lesson 5, the 18 research questions as a Power BI report: the same three charts per question as in Excel, with the visual type, the fields in each well and the filters |
| | `powerbi-07-downloads.html`, `data/northwind/` | Downloads: the ready `Northwind_Compatible.pbix` (saved in the legacy report format, PBIR-Legacy, so it opens in older Power BI Desktop versions; `Northwind.pbix`, saved as PBIR, stays in the folder but is not linked), the 8 Power Query files, and the database as SQL for SQLite and PostgreSQL (`northwind-sqlite.sql`, `northwind-postgres.sql`) plus a ready `northwind-1996.db`, with build steps (DB Browser for SQLite, pgAdmin, command line), a row-count check, the differences from sql-practice.com (original 1996–1998 dates, `unit_price` in `order_details`, extra tables) and an optional ODBC connection |
| Power BI for teachers (Power BI למורים) | `powerbi-teacher-01-file-setup.html`, `data/power-query/*.pq` | Building the pupils' `Northwind.pbix` from 8 Power Query files with the data embedded (no ODBC, no external file; dates shifted +20 years as on sql-practice.com, prices and discounts rounded to 2 decimals), the 7 relationships, summarization of id columns, saving and testing |
| | `powerbi-teacher-02-lesson1.html` | Teacher guide for lesson 1: what to build and show at each step, the filter direction in the model, and what Power BI does instead of SQL |
| | `powerbi-teacher-05-lesson1-presentation.html` | Presentation for lesson 1 (14 slides): drawn Power BI Desktop windows showing each lesson-1 page after it is built, filled with the real Northwind data (dates +20 years), in each state: before and after clicking a customer and an order, a page filter (Brazil), country/city and date slicers, and the shippers, products and employees pages; an SQL-vs-Power BI recap and teacher notes. Illustrations, not screenshots |
| | `powerbi-teacher-06-lesson2-presentation.html`, `powerbi-teacher-07-lesson4-presentation.html` | Presentations for lessons 2 (19 slides) and 4 (18 slides): a drawn Power BI Desktop window per task with the finished visual (cards, tables, column, bar, line, donut, matrix, slicers) and the real data, the task's answer in the caption, and teacher notes. Illustrations, not screenshots |
| | `powerbi-teacher-03-lesson2.html`, `powerbi-teacher-04-lesson4.html` | Teacher pages for lessons 2 and 4: the tasks with fields and steps, and an answer table checked against the data. **Published with the answers on purpose** (unlike the homework answer keys) |
| Homework (עבודות בית) | `assignments-01-homework.html` | 25 new questions to hand in, parallel to the practice sheet, questions only. Print-ready |
| | `assignments-02-research-questions.html` | The 18 research questions of `analysis-02` as homework for self-study: hypothesis, variables and the query that computes the statistics, with empty fields for the result, its interpretation, the verdict on the hypothesis and the business meaning. No results or conclusions; a copy button per query. Print-ready |
| Final project (פרויקט גמר) | `project-01-proposal-guide.html`, `project-02-datasets.html` | Guide for the specialization project: the project as Data Analyst work (running example: road accidents for the Ministry of Transport), client persona and analytic goal, a main and a supporting data file (a single data set each) joined on a shared key, 10 example pairs, 5 research questions with 3–4 charts each and example charts, dashboard structure, common mistakes, a checklist and a proposal form; a list of 14 dataset pairs (main + supporting file from different sources) that meet the guide, with keys, example questions and join pitfalls, plus rejected datasets, university/research-institute data archives and sites for supporting files |

In the presentations (`lessons-*`), every animation is preceded by an explanation or query-analysis slide: the question in words, what each clause of the query means (hovering a card highlights its line in the query), the steps the engine has to take, and what the result will look like.

All the question sets are graded in the same five stages: aggregate functions, `GROUP BY`, `HAVING`, grouping over several tables (`JOIN`), and a challenge.

## Building and updating index.html

`index.html` is the only navigation file of the site. These rules apply every time it is created or changed.

### Principles

1. **One file for all lists.** Every list of documents (home page, topic lists, search results) is shown by `index.html`. Do not create separate list pages.
2. **Data and code are separate.** The content is in one place: the `TOPICS` data in the `<script>` at the bottom of the file. The code under it builds every view from that data. Adding, changing or removing a document means editing `TOPICS` only.
3. **Each document is listed once.** A document has exactly one line in `TOPICS`, inside its topic.
4. **Search covers only the lists.** Whatever should be findable must be written in the title (`t`) or the description (`d`).

### The data: topics

| Field | Meaning | Rules |
|---|---|---|
| `id` | Topic id, used in the URL (`#practice`) and in the back links of the topic's pages | Lowercase English letters and hyphens, the same as the file-name prefix of the topic's pages. `q` is reserved. **Never change it after it is published** |
| `title` | Topic name, in Hebrew | Shown on the card and as the title of the topic view. Searched |
| `count` | Summary under the title, for example `"3 דפים · 145 שאלות"` | Written by hand. **Update it whenever a document is added or removed** |
| `desc` | Text of the card on the home page | One or two short sentences |
| `lead` | Text under the title of the topic view | May be longer than `desc` |
| `items` | The topic's documents | See below |

Current topic ids: `curriculum`, `database`, `formulas`, `lessons`, `practice`, `statistics`, `analyst`, `analysis`, `charts`, `powerbi`, `powerbi-teacher`, `assignments`, `project`. `q` is reserved.

### The data: documents

| Field | Meaning | Rules |
|---|---|---|
| `no` | Number shown beside the title | Two digits as a string (`"03"`), equal to the `NN` in the file name |
| `href` | The file | File name relative to the site root. A `.pdf` opens in a new tab automatically |
| `t` | Title | Hebrew, as on the page itself. Searched |
| `q` | Chip on the right | `"25 שאלות"` for question pages, otherwise a short label such as `"דף עזר"` |
| `d` | Description | One to three sentences. Plain text; SQL words may be wrapped in `<code>…</code>`. Searched |
| `homework` | `homework:true` marks a homework to hand in | Shows the "עבודת בית" tag. Every homework goes in the topic `assignments` (עבודות בית), the one list of homework on the site. Leave it out for any other page |

### Writing the strings

- Every value is a JavaScript string in double quotes, and every entry ends with a comma. **A single missing comma or quote stops the whole page from showing**, so open the page after every change.
- Inside a string use the Hebrew marks ׳ and ״, never a plain `"`. If a plain double quote is unavoidable, write it as `\"`.
- Do not use `&`, `<` or `>` outside a `<code>` tag; write "ו" instead of `&`.

## Repository layout

```
learn_sql/
├── index.html                       all navigation: home page, topic lists (#<topic-id>) and search (#q=…)
├── curriculum-NN-<name>.html        curriculum plans (01 the whole programme across grades 10–12 with the topic ladder, 02 the grade-10 curriculum and the alternative assessment project, 03 the grade-10 concept key, 04 the grade-11 curriculum and the bagrut exam, 05 the grade-11 concept key, 06 how to run the grade-10 alternative assessment)
├── database-NN-<name>.html          Northwind database reference (01 short tables, 02 detailed schema, 03 presentation, 04 what is a database, 05 data modelling: ERD, fact vs dimension, star schema, data lake)
├── formulas-NN-<name>.html          SQL formula sheet
├── lessons-NN-<name>.html           animated presentations for class (01 primary and foreign keys, 02 GROUP BY step by step, 03 JOIN products and categories, 04 JOIN and GROUP BY)
├── practice-NN-<name>.html          practice question sets (01 thirty, 02 ninety, 03 twenty-five)
├── statistics-NN-<name>.html         statistics in SQL (01 measures, normality and regression)
├── analyst-NN-<name>.html           Data Analyst training (01 guide, 02 presentation, 03–06 parts 1–2 in depth and exercises, 07–08 Northwind organization, 09–18 parts 3–7 in depth and exercises, 19 summary exercise)
├── analysis-NN-<name>.html           data analysis (01 research questions, 02 presentation with the answers)
├── charts-NN-<name>.html            data presentation (01 road accidents: one question, many charts; 02 type-based severity vs time, regressions; 03 weather, road surface and lighting; 04 example project proposal; 05 decision record on vehicle and travel data; 06 Power BI build instructions; 07 presentation of the Power BI pages; 08 companion document; 09 downloads); the work log is `תיעוד פרויקט עם AI.html`
├── powerbi-NN-<name>.html            Power BI for pupils (01 intro, 02 lesson 1 worksheet, 03 lesson 2 worksheet, 04 lesson 3 data preparation, 05 lesson 4 worksheet, 06 lesson 5 research questions, 07 downloads)
├── powerbi-teacher-NN-<name>.html    Power BI for teachers (01 building the pupils' file, 02 lesson 1, 03 lesson 2, 04 lesson 4, 05–07 presentations of lessons 1, 2 and 4; 03–04 with answers)
├── assignments-NN-<name>.html       homework (01 questions, 02 research questions)
├── project-NN-<name>.html           final project (01 proposal guide)
├── data/                            data files for download; data/sources/ holds the original CBS files (accidents PUF 2020–2024 with code dictionary, localities 2021, socio-economic index 2019, peripherality index 2020); (accidents-2020-2024.csv; supporting accident-type-severity.csv; derived accident-weather-features.csv keyed on מספר; supporting vehicles-per-year.csv keyed on שנה, CBS vehicle counts and km travelled; power-query/*.pq, the 8 Northwind tables as Power Query queries with the data embedded; northwind/, the Power BI file and the Northwind database as SQL scripts and a SQLite file)
├── brand.css                       colours of מגמת מידע ונתונים, shared by every page
├── logo.png                        track logo (temporary copy cut from a slide)
├── font-size.js                     text-size control shown on every page
├── README.md
└── LICENSE                          CC0 1.0 Universal
```

Every page is a single self-contained HTML file: styles and scripts are inline, there is no framework, and the only external resource is Google Fonts (Rubik, Assistant, JetBrains Mono). Pages support light and dark mode automatically. The colours come from `brand.css`, which every page loads after its own `<style>`: it holds the logo colours (`--brand-blue`, `--brand-yellow`, `--brand-gray`, `--brand-navy`, for decoration only) and the role colours the pages already use (`--bg`, `--paper`, `--ink`, `--muted`, `--accent`, `--mark` …) for light and dark mode, all readable at 4.5:1 or better. Pages without a dark mode set `data-theme="light"` on `<html>`. The other shared file is `font-size.js`, which adds a text-size control (א− / 100% / א+, from 85% to 200%) to every page; the chosen size is remembered across pages and visits in the same browser. The pages set their sizes in `px`, so the control scales the whole page with CSS `zoom`. In the question viewers and the presentations the control sits in the navigation bar (an element with `id="fs-slot"`); on other pages it floats in the bottom-left corner.

## Adding a new page

1. **Name the file** `<topic>-NN-<short-name>.html`, where `NN` is the page's order within its topic.
2. **Copy the layout** of an existing page of the same kind: a question viewer (`practice-01-30-questions.html`, two pages per question with slides and document views) or a question sheet (`practice-03-25-questions.html`).
3. **Check every query on sql-practice.com** (northwind.db) and copy the results from there.
4. **Add the shared files**: `<link rel="stylesheet" href="brand.css">` after the page's own `<style>`, and the text-size control with `<script src="font-size.js"></script>` just before `</head>`, and a back link `<a class="site-back" href="index.html#<topic-id>">→ חזרה לנושא: …</a>` at the top of the page.
5. **Register the page in `index.html`**: add its entry to `TOPICS` and update the topic's `count`.
6. **Commit and push** to `main`.

## Answer keys

Solutions to homework are kept **outside this repository**, in the private folder `learn_sql-answers` next to it, so students cannot see them on GitHub or on the published site. Never add them to this folder.

## License

The content is released under [CC0 1.0 Universal](LICENSE). It may be freely copied, adapted and used for teaching.
