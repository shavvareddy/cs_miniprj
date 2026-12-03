import string
from app import app
from generator import CHARSETS, generate_password, check_strength

c = app.test_client()
ALL = list(CHARSETS)
def post(length, types): return c.post("/", data={"length": length, "types": types}).get_data(as_text=True)
def raises(*a):
    try: generate_password(*a)
    except ValueError: return True
    return False
def has_all(p): return all(set(p) & set(s) for s in CHARSETS.values())

tests = [
 c.get("/").status_code == 200,
 len(generate_password(16, ALL)) == 16,
 all(has_all(generate_password(8, ALL)) for _ in range(2000)),
 set(generate_password(40, ["digits"])) <= set(string.digits),
 raises(7, ALL) and "between 8 and 64" in post(7, ALL),
 raises(65, ALL),
 len(generate_password(8, ALL)) == 8 and len(generate_password(64, ALL)) == 64,
 "at least one character type" in post(12, []),
 "valid number" in post("abc", ALL),
 len({generate_password(16, ALL) for _ in range(10000)}) == 10000,
 check_strength(8, ["lower"])[0] == "Weak" and check_strength(12, ["lower","digits"])[0] == "Medium" and check_strength(16, ALL)[0] == "Strong",
 c.get("/").headers["Cache-Control"] == "no-store",
]
for i, ok in enumerate(tests, 1): print(i, "PASS" if ok else "FAIL")
for a in [(8,["lower"]),(12,["lower","digits"]),(16,ALL)]: print(a, check_strength(*a))