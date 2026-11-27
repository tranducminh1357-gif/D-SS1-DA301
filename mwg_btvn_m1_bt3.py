import os
import pandas as pd

CSV_PATH = r"c:\Users\Admin\Documents\DA301\datasets\mwg_manual_reporting_workflow.csv"

if os.path.exists(CSV_PATH):
    df = pd.read_csv(CSV_PATH)
    print(f"Loaded full dataset: {len(df)} rows")
else:
    print("NOTE: mwg_manual_reporting_workflow.csv not found; verifying 8-row sample + Control Totals from assignment.")
    df_sample = pd.DataFrame([
        ("ST_001", "MWG Chi nhanh 1", "Mien Trung", "Laptop", 535.0, 476.0, 95, 3.7),
        ("ST_002", "MWG Chi nhanh 2", "Mien Nam", "Phu kien", 570.0, 530.0, 106, 4.9),
        ("ST_003", "MWG Chi nhanh 3", "Tay Nguyen", "Dien gia dung", 605.0, 586.0, 117, 6.1),
        ("ST_004", "MWG Chi nhanh 4", "Mien Tay", "Dong ho", 640.0, 646.0, 129, 7.3),
        ("ST_005", "MWG Chi nhanh 5", "Mien Bac", "Dien thoai", 675.0, 708.0, 141, 8.5),
        ("ST_006", "MWG Chi nhanh 6", "Mien Trung", "Laptop", 710.0, 660.0, 132, 9.7),
        ("ST_007", "MWG Chi nhanh 7", "Mien Nam", "Phu kien", 745.0, 714.0, 143, 10.9),
        ("ST_008", "MWG Chi nhanh 8", "Tay Nguyen", "Dien gia dung", 780.0, 770.0, 154, 12.1),
    ], columns=["store_id", "store_name", "region", "category", "target_revenue_mil", "actual_revenue_mil", "units_sold", "stockout_rate_pct"])

    df_sample["Gap_mil"] = df_sample["actual_revenue_mil"] - df_sample["target_revenue_mil"]
    alert_sample = df_sample[df_sample["stockout_rate_pct"] > 5.0].copy()
    print("\n=== 8-ROW SAMPLE: stockout_rate_pct > 5.0 ===")
    print(alert_sample[["store_id", "store_name", "region", "category", "stockout_rate_pct", "Gap_mil"]].to_string(index=False))
    print(f"Sample >5% count: {len(alert_sample)}/8 | Sample >5% Total Gap_mil: {alert_sample['Gap_mil'].sum():.1f}")

    # Verify Control Totals across 5 regions (40 stores)
    df_regions = pd.DataFrame([
        ("Mien Bac", 8, 7100.0, 6969.0),
        ("Tay Nguyen", 8, 6540.0, 6404.0),
        ("Mien Tay", 8, 6820.0, 6671.0),
        ("Mien Nam", 8, 7060.0, 6777.0),
        ("Mien Trung", 8, 6780.0, 6431.0),
    ], columns=["region", "stores", "target_mil", "actual_mil"])
    df_regions["gap_mil"] = df_regions["actual_mil"] - df_regions["target_mil"]
    df_regions["completion_pct"] = (df_regions["actual_mil"] / df_regions["target_mil"] * 100).round(2)

    print("\n=== CONTROL TOTALS VERIFICATION (40 STORES) ===")
    print(df_regions.to_string(index=False))
    tot_t = df_regions["target_mil"].sum()
    tot_a = df_regions["actual_mil"].sum()
    tot_g = df_regions["gap_mil"].sum()
    print(f"Chain Target: {tot_t:.1f} | Chain Actual: {tot_a:.1f} | Chain Gap: {tot_g:.1f} | Completion: {tot_a/tot_t*100:.2f}%")

