# Generate analytical CSV exports, workbook and written summaries.
from __future__ import annotations
import json
from pathlib import Path
import pandas as pd
from analytics import (ROOT, OUTPUT_DIR, CLEAN_DATA_PATH, load_and_clean, product_metrics,
    division_metrics, monthly_metrics, summarize, pareto_table, concentration_metrics,
    factory_metrics, risk_register, portfolio_kpis, write_json)

def main():
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    if CLEAN_DATA_PATH.exists():
        df = pd.read_csv(CLEAN_DATA_PATH, parse_dates=["order_date", "ship_date", "month"])
        # Re-run the source validation to preserve a complete quality report.
        _, quality = load_and_clean()
    else:
        df, quality = load_and_clean()
        CLEAN_DATA_PATH.parent.mkdir(parents=True, exist_ok=True)
        df.to_csv(CLEAN_DATA_PATH, index=False)
    products = product_metrics(df)
    divisions = division_metrics(df)
    regions = summarize(df, ["region"])
    states = summarize(df, ["state"]).sort_values("revenue", ascending=False)
    factories = factory_metrics(df)
    monthly = monthly_metrics(df)
    risks = risk_register(products)
    pareto_profit = pareto_table(products, "gross_profit")
    pareto_revenue = pareto_table(products, "revenue")
    tables = {
        "product_metrics.csv": products, "division_metrics.csv": divisions,
        "region_metrics.csv": regions, "state_metrics.csv": states,
        "factory_metrics.csv": factories, "monthly_metrics.csv": monthly,
        "risk_register.csv": risks, "pareto_profit.csv": pareto_profit,
        "pareto_revenue.csv": pareto_revenue,
    }
    for name, frame in tables.items(): frame.to_csv(OUTPUT_DIR / name, index=False)
    kpis = portfolio_kpis(df, products)
    concentration = concentration_metrics(products)
    write_json(OUTPUT_DIR / "data_quality_report.json", quality)
    write_json(OUTPUT_DIR / "kpi_summary.json", kpis)
    write_json(OUTPUT_DIR / "concentration_metrics.json", concentration)
    workbook = OUTPUT_DIR / "Nassau_Profitability_Analysis.xlsx"
    with pd.ExcelWriter(workbook, engine="openpyxl") as writer:
        pd.DataFrame([{"Metric": k, "Value": str(v)} for k,v in kpis.items()]).to_excel(writer, sheet_name="KPIs", index=False)
        pd.DataFrame([{"Check": k, "Result": json.dumps(v, default=str)} for k,v in quality.items()]).to_excel(writer, sheet_name="Data quality", index=False)
        for name, frame in tables.items(): frame.to_excel(writer, sheet_name=name.replace(".csv", "")[:31], index=False)
    margin = kpis["gross_margin_pct"]
    brief = f'''# Nassau Candy Distributor — Executive Summary\n\n## Portfolio snapshot\n\n- Revenue: **${kpis['revenue']:,.2f}**\n- Gross profit: **${kpis['gross_profit']:,.2f}**\n- Gross margin: **{margin:.2f}%** (weighted: total gross profit / total sales)\n- Products: **{kpis['products']}** across **{kpis['divisions']}** divisions\n- Order lines: **{kpis['order_lines']:,}** across **{kpis['orders']:,}** orders\n- Top-five product profit share: **{kpis.get('top5_profit_share_pct',0):.2f}%**\n\n## Highest-profit products\n\n{products.nlargest(5,'gross_profit')[['product_name','division','revenue','gross_profit','gross_margin_pct']].to_markdown(index=False)}\n\n## Division performance\n\n{divisions[['division','revenue','gross_profit','gross_margin_pct']].to_markdown(index=False)}\n\n## Management recommendations\n\n1. Review material products below the selected gross-margin benchmark for pricing and sourcing opportunities.\n2. Protect availability of high-profit products while monitoring their profit concentration.\n3. Evaluate low-revenue, low-profit products using strategic, customer and lifecycle context before rationalization.\n4. Improve source-system date quality before making delivery-time or route-efficiency claims.\n\n## Important limitations\n\nGross profit is supplied as Sales minus Cost. It is not net profit and does not include freight, warehousing, overhead, discounts or tax unless embedded in the supplied cost. Factory assignments and coordinates are reference mappings from the project brief, not observed shipment records.\n'''
    (OUTPUT_DIR / "Executive_Summary_Government_Stakeholders.md").write_text(brief, encoding="utf-8")
    research = f'''# Product Line Profitability & Margin Performance Analysis\n\n## Objective\nAssess product, division, cost and profit concentration using order-line financial records.\n\n## Data and method\nThe supplied file contains {len(df):,} validated order lines, {df['product_name'].nunique()} products and {df['division'].nunique()} divisions. Gross profit is reconciled to sales less cost. Product and division gross margins are calculated as aggregate gross profit divided by aggregate sales. Monthly margin volatility is the standard deviation of monthly weighted margins for active months.\n\n## Results\nPortfolio revenue was ${kpis['revenue']:,.2f}; gross profit was ${kpis['gross_profit']:,.2f}; weighted gross margin was {margin:.2f}%. The five leading products contributed {kpis.get('top5_profit_share_pct',0):.2f}% of gross profit.\n\n### Division results\n{divisions[['division','revenue','gross_profit','gross_margin_pct']].to_markdown(index=False)}\n\n### Highest profit products\n{products.nlargest(10,'gross_profit')[['product_name','division','revenue','gross_profit','gross_margin_pct']].to_markdown(index=False)}\n\n## Recommendations\nPrioritize controlled repricing and supplier-cost reviews for products with material revenue and below-benchmark margin. Use contribution and lifecycle evidence before discontinuation. Treat portfolio concentration as internal dependency exposure, not market concentration.\n\n## Limitations\nThe dataset does not provide freight expense, inventory, supplier quotes, discounts, returns, channel costs, capacity, traffic or verified shipping routes. Factory location mapping is supplied reference data only.\n'''
    (OUTPUT_DIR / "Research_Paper_Nassau_Candy_Profitability.md").write_text(research, encoding="utf-8")
    try:
        from docx import Document
        for md_name, docx_name in [("Executive_Summary_Government_Stakeholders.md","Executive_Summary_Government_Stakeholders.docx"),("Research_Paper_Nassau_Candy_Profitability.md","Research_Paper_Nassau_Candy_Profitability.docx")]:
            doc=Document()
            for line in (OUTPUT_DIR/md_name).read_text(encoding="utf-8").splitlines():
                if line.startswith("# "): doc.add_heading(line[2:],0)
                elif line.startswith("## "): doc.add_heading(line[3:],1)
                elif line.startswith("### "): doc.add_heading(line[4:],2)
                elif line.startswith("- "): doc.add_paragraph(line[2:], style="List Bullet")
                elif line.strip(): doc.add_paragraph(line)
            doc.save(OUTPUT_DIR/docx_name)
    except ImportError:
        print("python-docx not installed; Markdown reports were generated.")
    print(f"Completed. Clean rows={len(df):,}; revenue=${kpis['revenue']:,.2f}; gross margin={margin:.2f}%")
    print(f"Outputs: {OUTPUT_DIR}")
if __name__ == "__main__": main()
