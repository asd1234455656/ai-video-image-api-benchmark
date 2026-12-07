#!/usr/bin/env python3
"""
Generate up-to-date Markdown pricing tables from data/models.json.
Usage:
    python3 scripts/generate_table.py --rate 7.2
"""
import argparse
import json
from pathlib import Path


def format_usd(rmb: float, rate: float) -> str:
    usd = rmb / rate
    if usd < 0.01:
        return f"~${usd:.4f}"
    return f"~${usd:.3f}"


def main() -> None:
    parser = argparse.ArgumentParser(description="Generate multimodal API benchmark tables.")
    parser.add_argument("--rate", type=float, default=None, help="RMB per 1 USD exchange rate")
    args = parser.parse_args()

    data_path = Path(__file__).resolve().parent.parent / "data" / "models.json"
    data = json.loads(data_path.read_text(encoding="utf-8"))
    rate = args.rate or data.get("usd_rmb_rate", 7.2)

    print(f"<!-- Generated with exchange rate: 1 USD = {rate} RMB | Verified: {data['last_verified']} -->\n")

    print("## Video Generation Models (USD Approx. / RMB)\n")
    print("| Model ID | Developer | Billing Unit | Price (USD Approx.) | Price (RMB) | Direct China KYC? | Key Capabilities |")
    print("| :--- | :--- | :--- | :---: | :---: | :---: | :--- |")
    for m in data["video_models"]:
        unit = "/sec" if m["billing_unit"] == "per_second" else "/req"
        usd = format_usd(m["tudou_rmb"], rate) + unit
        rmb = f"¥{m['tudou_rmb']}{unit}"
        kyc = "Yes (waived via gateway)" if m["china_kyc_direct"] else "No"
        print(f"| `{m['model_id']}` | {m['developer']} | {m['billing_unit']} | **{usd}** | {rmb} | {kyc} | {m['features']} |")

    print("\n## Image Generation Models (USD Approx. / RMB)\n")
    print("| Model ID | Developer | Price (USD Approx.) | Price (RMB) | Async Batch? | Key Capabilities |")
    print("| :--- | :--- | :---: | :---: | :---: | :--- |")
    for m in data["image_models"]:
        usd = format_usd(m["tudou_rmb"], rate) + "/req"
        rmb = f"¥{m['tudou_rmb']}/req"
        async_flag = "Yes (`-async`)" if m["async_supported"] else "Sync"
        print(f"| `{m['model_id']}` | {m['developer']} | **{usd}** | {rmb} | {async_flag} | {m['features']} |")


if __name__ == "__main__":
    main()
