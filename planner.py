import csv,sys
FIELDS=["title","hook","script_status","voiceover_status","thumbnail_text","upload_date"]
def add_row(path,row):
    missing=[f for f in FIELDS if not row.get(f)]
    if missing: raise ValueError("Missing: "+", ".join(missing))
    with open(path,"a",newline="",encoding="utf-8") as f:
        w=csv.DictWriter(f,fieldnames=FIELDS)
        if f.tell()==0: w.writeheader()
        w.writerow(row)
if __name__=="__main__":
    add_row(sys.argv[1],dict(zip(FIELDS,sys.argv[2:8]))); print("Added")
