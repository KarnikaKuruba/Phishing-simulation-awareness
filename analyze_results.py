import argparse, pandas as pd
import matplotlib.pyplot as plt

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--events", required=True, help="events.csv from send_campaign.py")
    args = ap.parse_args()

    df = pd.read_csv(args.events)
    print("Events sample:")
    print(df.head())

    counts = df["status"].value_counts()
    print("\nStatus counts:\n", counts)

    # Simple chart
    plt.figure()
    counts.plot(kind="bar", title="Campaign Status Counts")
    plt.xlabel("Status")
    plt.ylabel("Count")
    out = "campaign_status.png"
    plt.savefig(out, bbox_inches="tight")
    print(f"Saved chart -> {out}")

if __name__ == "__main__":
    main()
