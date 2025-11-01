import argparse, csv, uuid, time, os
from datetime import datetime

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--recipients", required=True, help="CSV with name,email")
    ap.add_argument("--template", required=True, help="Text template with {name} and {token}")
    ap.add_argument("--dry-run", action="store_true", help="Write .eml files instead of sending")
    ap.add_argument("--out", default="events.csv", help="Output CSV for sent events")
    args = ap.parse_args()

    with open(args.template, "r", encoding="utf-8") as f:
        template = f.read()

    os.makedirs("out_eml", exist_ok=True)
    with open(args.recipients, newline="", encoding="utf-8") as r, open(args.out, "w", newline="", encoding="utf-8") as w:
        reader = csv.DictReader(r)
        writer = csv.DictWriter(w, fieldnames=["timestamp","name","email","token","status"])
        writer.writeheader()
        for row in reader:
            token = str(uuid.uuid4())
            body = template.format(name=row["name"], token=token)
            # In dry-run, save .eml-like files; swap with SMTP send in real envs.
            status = "queued"
            if args.dry_run:
                fname = f"out_eml/{row['email'].replace('@','_at_')}_{token}.eml"
                with open(fname, "w", encoding="utf-8") as eml:
                    eml.write(f"Subject: Password reset required
To: {row['email']}

{body}
")
                status = "dry-run"
            writer.writerow({
                "timestamp": datetime.utcnow().isoformat(),
                "name": row["name"],
                "email": row["email"],
                "token": token,
                "status": status
            })

if __name__ == "__main__":
    main()
