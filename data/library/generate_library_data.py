"""Generate sample data for the school library (the librarian's data).

Tables: classes, students (FK class_id), books (with copies), loans (FK student_id, book_id).
~200 loans over school year 2025-2026, growing month by month.
Rules kept: a book is never lent to more copies than the library owns at once;
a student holds at most 2 books at once and never the same book twice at once;
loans and returns happen only on school days (Sun-Thu).
"""
import random, datetime as dt, json, csv, sqlite3, os

random.seed(20261214)
OUT = os.path.dirname(os.path.abspath(__file__)) + "/out"
os.makedirs(OUT, exist_ok=True)

classes = [
    # class_id, class_name, grade, class_no, homeroom_teacher
    (1, "י1", 10, 1, "רונית אלמוג"),
    (2, "י2", 10, 2, "יוסי ברק"),
    (3, "יא1", 11, 1, "מיכל דהן"),
    (4, "יא2", 11, 2, "דורית שמעוני"),
    (5, "יב1", 12, 1, "שושנה כרמי"),
    (6, "יב2", 12, 2, "אבי לוטן"),
]

first = ["נועה", "דניאל", "תמר", "איתי", "מאיה", "יואב", "שירה", "עומר", "ליה", "רועי", "אגם", "נדב",
         "הילה", "אורי", "יעל", "גיא", "רוני", "עידו", "מיכל", "אלון", "טל", "שקד", "אביב", "ענבל",
         "אריאל", "נגה", "איתמר", "דנה", "עמית", "הדר", "יונתן", "רותם", "בן", "אלה", "שחר", "ליאור"]
last = ["לוי", "כהן", "מזרחי", "פרץ", "ביטון", "אברהם", "פרידמן", "שפירא", "דהן", "אזולאי", "גבאי", "חדד",
        "מלכה", "אוחיון", "רוזן", "בן דוד", "שלום", "קפלן", "גולן", "סויסה", "וקנין", "טל", "אדלר", "ברגר",
        "נחום", "חזן", "יוסף", "ששון", "עמר", "פלד", "זילברמן", "שגיא", "אלוני", "רביבו", "הרשקו", "דגן"]

# students: 6 per class; the first three are the students from the presentation
students = [(1, "נועה", "לוי", 4, "050-1234567"), (2, "נועה", "לוי", 3, "052-9998877"),
            (3, "דניאל", "כהן", 3, "052-7654321")]
used = {("נועה", "לוי"), ("דניאל", "כהן")}
per_class = {c[0]: 0 for c in classes}
for s in students: per_class[s[3]] += 1
sid = 4
pool = [(f, l) for f in first for l in last]
random.shuffle(pool)
for c in classes:
    while per_class[c[0]] < 6:
        f, l = pool.pop()
        if (f, l) in used or f in [x[1] for x in students if x[3] == c[0]]:
            continue
        used.add((f, l))
        phone = f"05{random.choice([0,2,3,4,8])}-{random.randint(1000000, 9999999)}"
        students.append((sid, f, l, c[0], phone)); sid += 1; per_class[c[0]] += 1
students.sort(key=lambda s: s[0])

books = [
    # book_id, title, author, genre, copies, popularity weight
    (1, "הנסיך הקטן", "אנטואן דה סנט־אכזופרי", "קלאסיקה", 2, 4),
    (2, "1984", "ג׳ורג׳ אורוול", "דיסטופיה", 2, 6),
    (3, "חסמבה", "יגאל מוסינזון", "הרפתקאות", 1, 2),
    (4, "הארי פוטר ואבן החכמים", "ג׳.ק. רולינג", "פנטזיה", 3, 12),
    (5, "משחקי הרעב", "סוזן קולינס", "דיסטופיה", 3, 10),
    (6, "אחוות הטבעת", "ג׳.ר.ר. טולקין", "פנטזיה", 2, 6),
    (7, "ההוביט", "ג׳.ר.ר. טולקין", "פנטזיה", 2, 7),
    (8, "סיפור על אהבה וחושך", "עמוס עוז", "ספרות ישראלית", 1, 2),
    (9, "מיכאל שלי", "עמוס עוז", "ספרות ישראלית", 1, 3),
    (10, "קיצור תולדות האנושות", "יובל נח הררי", "עיון", 2, 6),
    (11, "היומן של אנה פרנק", "אנה פרנק", "ביוגרפיה", 2, 5),
    (12, "הזקן והים", "ארנסט המינגוויי", "קלאסיקה", 1, 2),
    (13, "חוות החיות", "ג׳ורג׳ אורוול", "קלאסיקה", 2, 6),
    (14, "האלכימאי", "פאולו קואלו", "קלאסיקה", 2, 5),
    (15, "פרסי ג׳קסון וגנב הברק", "ריק ריורדן", "פנטזיה", 2, 9),
    (16, "אליס בארץ הפלאות", "לואיס קרול", "קלאסיקה", 1, 2),
    (17, "מלכת היופי של ירושלים", "שרית ישי־לוי", "ספרות ישראלית", 1, 4),
    (18, "הפיזיקה של הבלתי אפשרי", "מיצ׳יו קאקו", "עיון", 1, 3),
    (19, "דון קישוט", "מיגל דה סרוונטס", "קלאסיקה", 1, 1),
    (20, "שלושה בסירה אחת", "ג׳רום ק. ג׳רום", "הומור", 1, 2),
    (21, "ספר הדקדוק הפנימי", "דויד גרוסמן", "ספרות ישראלית", 1, 2),
    (22, "אישה בורחת מבשורה", "דויד גרוסמן", "ספרות ישראלית", 1, 2),
    (23, "מדריך הטרמפיסט לגלקסיה", "דאגלס אדמס", "מדע בדיוני", 2, 6),
    (24, "דיונה", "פרנק הרברט", "מדע בדיוני", 1, 4),
]

# loans per month: grows through the year (sum = 200)
months = [(2025, 9, 8), (2025, 10, 10), (2025, 11, 14), (2025, 12, 16), (2026, 1, 18),
          (2026, 2, 21), (2026, 3, 24), (2026, 4, 26), (2026, 5, 30), (2026, 6, 33)]
assert sum(m[2] for m in months) == 200
YEAR_END = dt.date(2026, 6, 18)   # last day of the school year (Thursday)
LAST_LOAN = dt.date(2026, 6, 15)  # the library stops lending three days before

# how much each class borrows; grade 12 levels off in May-June (bagrut exams)
def class_weight(class_id, month):
    base = {1: 0.8, 2: 1.0, 3: 1.4, 4: 1.25, 5: 0.75, 6: 0.9}[class_id]
    if class_id in (5, 6) and month in (5, 6):
        base *= 0.55
    return base

def school_day(d):          # Sun=6, Mon..Thu=0..3 in Python's weekday()
    return d.weekday() in (6, 0, 1, 2, 3)

def days_in_month(y, m):
    first_d = dt.date(y, m, 1)
    last_d = (dt.date(y + (m == 12), m % 12 + 1, 1) - dt.timedelta(days=1))
    last_d = min(last_d, LAST_LOAN)
    return [first_d + dt.timedelta(days=i) for i in range((last_d - first_d).days + 1)
            if school_day(first_d + dt.timedelta(days=i))]

loans = []   # dicts
def busy(pred, d):
    return [l for l in loans if pred(l) and l["loan_date"] <= d and (l["return_date"] is None or l["return_date"] > d)]

lid = 1
for (y, m, n) in months:
    days = days_in_month(y, m)
    # spread n loans over the month, sorted by date
    dates = sorted(random.choice(days) for _ in range(n))
    for d in dates:
        for _attempt in range(200):
            cw = [class_weight(c[0], m) for c in classes]
            cls = random.choices(classes, weights=cw)[0]
            stu = random.choice([s for s in students if s[3] == cls[0]])
            bk = random.choices(books, weights=[b[5] for b in books])[0]
            if len(busy(lambda l: l["book_id"] == bk[0], d)) >= bk[4]:
                continue          # all copies are out
            mine = busy(lambda l: l["student_id"] == stu[0], d)
            if len(mine) >= 2 or any(l["book_id"] == bk[0] for l in mine):
                continue
            ret = d + dt.timedelta(days=random.randint(7, 21))
            while not school_day(ret):
                ret += dt.timedelta(days=1)
            if ret > YEAR_END:
                ret = YEAR_END    # everything comes back on the last day...
            loans.append({"loan_id": lid, "student_id": stu[0], "book_id": bk[0],
                          "loan_date": d, "return_date": ret})
            lid += 1
            break
        else:
            raise SystemExit(f"could not place a loan on {d}")

assert len(loans) == 200
# ...except 4 June loans that were never returned (lost or still with the student)
def fits(cand):
    for l in cand:
        others = [x for x in loans if x is not l and x["loan_date"] >= l["loan_date"]]
        same_book = [x for x in others if x["book_id"] == l["book_id"]]
        if len(same_book) + 1 > dict((b[0], b[4]) for b in books)[l["book_id"]] and same_book:
            return False
        if any(x["student_id"] == l["student_id"] for x in others):
            return False
    return True
june = [l for l in loans if l["loan_date"].month == 6]
for _ in range(500):
    cand = random.sample(june, 4)
    if fits(cand):
        for l in cand: l["return_date"] = None
        break
else:
    raise SystemExit("no valid set of unreturned loans")
# ---------------- validation ----------------
S = {s[0]: s for s in students}; B = {b[0]: b for b in books}; C = {c[0]: c for c in classes}
assert all(s[3] in C for s in students)
assert all(l["student_id"] in S and l["book_id"] in B for l in loans)
assert len({l["loan_id"] for l in loans}) == 200
for l in loans:
    assert school_day(l["loan_date"])
    if l["return_date"]:
        assert l["return_date"] > l["loan_date"] and school_day(l["return_date"])
# copies never exceeded / student limits, checked on every school day
day = dt.date(2025, 9, 1)
while day <= YEAR_END:
    out = [l for l in loans if l["loan_date"] <= day and (l["return_date"] is None or l["return_date"] > day)]
    for b in books:
        assert sum(1 for l in out if l["book_id"] == b[0]) <= b[4], (day, b)
    for s in students:
        mine = [l for l in out if l["student_id"] == s[0]]
        assert len(mine) <= 2 and len({l["book_id"] for l in mine}) == len(mine)
    day += dt.timedelta(days=1)
by_month = {}
for l in loans:
    k = l["loan_date"].strftime("%Y-%m"); by_month[k] = by_month.get(k, 0) + 1
vals = [by_month[k] for k in sorted(by_month)]
assert all(a < b for a, b in zip(vals, vals[1:])), vals
print("months:", vals, "not returned:", sum(l["return_date"] is None for l in loans))

# ---------------- export ----------------
iso = lambda d: d.isoformat() if d else None
cls_rows = [dict(class_id=c[0], class_name=c[1], grade=c[2], class_no=c[3], homeroom_teacher=c[4]) for c in classes]
stu_rows = [dict(student_id=s[0], first_name=s[1], last_name=s[2], class_id=s[3], phone=s[4]) for s in students]
book_rows = [dict(book_id=b[0], title=b[1], author=b[2], genre=b[3], copies=b[4]) for b in books]
loan_rows = [dict(loan_id=l["loan_id"], student_id=l["student_id"], book_id=l["book_id"],
                  loan_date=iso(l["loan_date"]), return_date=iso(l["return_date"])) for l in loans]
HEB_MONTH = {9: "ספטמבר", 10: "אוקטובר", 11: "נובמבר", 12: "דצמבר", 1: "ינואר", 2: "פברואר",
             3: "מרץ", 4: "אפריל", 5: "מאי", 6: "יוני"}
flat = []
for l in loans:
    s = S[l["student_id"]]; b = B[l["book_id"]]; c = C[s[3]]
    flat.append(dict(loan_id=l["loan_id"], loan_date=iso(l["loan_date"]),
                     month=l["loan_date"].strftime("%Y-%m"), month_name=HEB_MONTH[l["loan_date"].month],
                     return_date=iso(l["return_date"]),
                     days_out=(l["return_date"] - l["loan_date"]).days if l["return_date"] else None,
                     student_id=s[0], student_name=f"{s[1]} {s[2]}", class_name=c[1], grade=c[2],
                     book_id=b[0], title=b[1], author=b[2], genre=b[3]))

def write_csv(name, rows):
    with open(f"{OUT}/{name}.csv", "w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys())); w.writeheader()
        for r in rows: w.writerow({k: ("" if v is None else v) for k, v in r.items()})
for name, rows in [("classes", cls_rows), ("students", stu_rows), ("books", book_rows),
                   ("loans", loan_rows), ("loans_flat", flat)]:
    write_csv(name, rows)

# SQLite with real keys
db = f"{OUT}/library.db"
if os.path.exists(db): os.remove(db)
con = sqlite3.connect(db)
con.executescript("""
PRAGMA foreign_keys = ON;
CREATE TABLE classes (class_id INTEGER PRIMARY KEY, class_name TEXT NOT NULL UNIQUE, grade INTEGER NOT NULL,
  class_no INTEGER NOT NULL, homeroom_teacher TEXT);
CREATE TABLE students (student_id INTEGER PRIMARY KEY, first_name TEXT NOT NULL, last_name TEXT NOT NULL,
  class_id INTEGER NOT NULL REFERENCES classes(class_id), phone TEXT);
CREATE TABLE books (book_id INTEGER PRIMARY KEY, title TEXT NOT NULL, author TEXT, genre TEXT,
  copies INTEGER NOT NULL CHECK (copies > 0));
CREATE TABLE loans (loan_id INTEGER PRIMARY KEY, student_id INTEGER NOT NULL REFERENCES students(student_id),
  book_id INTEGER NOT NULL REFERENCES books(book_id), loan_date DATE NOT NULL, return_date DATE,
  CHECK (return_date IS NULL OR return_date > loan_date));
""")
for t, rows in [("classes", cls_rows), ("students", stu_rows), ("books", book_rows), ("loans", loan_rows)]:
    cols = list(rows[0].keys())
    con.executemany(f"INSERT INTO {t} ({','.join(cols)}) VALUES ({','.join('?'*len(cols))})",
                    [tuple(r[c] for c in cols) for r in rows])
con.commit()
assert con.execute("PRAGMA foreign_key_check").fetchall() == []
con.close()

json.dump(dict(classes=cls_rows, students=stu_rows, books=book_rows, loans=loan_rows),
          open(f"{OUT}/library.json", "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
print("students", len(students), "books", len(books), "classes", len(classes))
