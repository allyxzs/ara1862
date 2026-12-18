"""Scenic railway atlas core: season scoring, gradient and structure density."""
from __future__ import annotations

MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]


def season_factor(month: int, best_months: list[int]) -> tuple[float, str]:
    if month in best_months:
        return 1.0, "tag_peak"
    neighbours = {((m - 2) % 12) + 1 for m in best_months} | {(m % 12) + 1 for m in best_months}
    if month in neighbours:
        return 0.8, "tag_shoulder"
    return 0.55, "tag_off"


def atlas(data: dict) -> dict:
    month = data.get("month", 6)
    if not isinstance(month, int) or not 1 <= month <= 12:
        raise ValueError("month must be an integer 1-12")
    routes = data.get("routes") or []
    if not routes:
        raise ValueError("at least one route is required")
    warnings: list[str] = []

    def warn(code: str) -> None:
        if code not in warnings:
            warnings.append(code)

    items = []
    for r in routes:
        length = float(r["length_km"])
        if length <= 0:
            raise ValueError(f"{r.get('name')}: length_km must be > 0")
        gradient = float(r.get("elevation_gain_m", 0)) / length  # m per km == per mille
        structures = (int(r.get("tunnels", 0)) + int(r.get("viaducts", 0))) / length * 10
        factor, tag = season_factor(month, [int(m) for m in r.get("best_months", [])])
        score = round(float(r.get("scenic", 0)) * factor, 2)
        if int(r.get("booking_lead_days", 0)) >= 60:
            warn("warn_book")
        if float(r.get("max_altitude_m", 0)) >= 2000:
            warn("warn_altitude")
        if gradient > 25:
            warn("warn_steep")
        items.append({
            "name": r["name"], "country": r.get("country", ""), "length_km": length,
            "gradient": round(gradient, 1), "structures": round(structures, 1),
            "max_altitude_m": float(r.get("max_altitude_m", 0)),
            "booking_lead_days": int(r.get("booking_lead_days", 0)),
            "score": score, "tag": tag,
        })
    items.sort(key=lambda x: -x["score"])
    return {
        "month": month, "month_name": MONTHS[month - 1], "items": items,
        "total_km": round(sum(i["length_km"] for i in items), 1),
        "highest_m": max(i["max_altitude_m"] for i in items),
        "best_now": items[0]["name"], "warnings": warnings,
    }


DEMO = {'month': 6, 'routes': [{'name': 'Glacier Line', 'country': 'Alps (fictional)', 'length_km': 145, 'elevation_gain_m': 1820, 'max_altitude_m': 2253, 'tunnels': 55, 'viaducts': 196, 'best_months': [6, 7, 8, 9], 'booking_lead_days': 90, 'scenic': 9.6}, {'name': 'Coastal Cliff Railway', 'country': 'Atlantic (fictional)', 'length_km': 92, 'elevation_gain_m': 640, 'max_altitude_m': 420, 'tunnels': 31, 'viaducts': 18, 'best_months': [5, 6, 7, 8], 'booking_lead_days': 30, 'scenic': 8.8}, {'name': 'Highland Moor Line', 'country': 'North (fictional)', 'length_km': 264, 'elevation_gain_m': 890, 'max_altitude_m': 512, 'tunnels': 4, 'viaducts': 33, 'best_months': [7, 8], 'booking_lead_days': 45, 'scenic': 9.0}, {'name': 'Canyon Switchback', 'country': 'Desert (fictional)', 'length_km': 118, 'elevation_gain_m': 1450, 'max_altitude_m': 1980, 'tunnels': 22, 'viaducts': 9, 'best_months': [3, 4, 10, 11], 'booking_lead_days': 60, 'scenic': 8.4}, {'name': 'Fjord Edge Railway', 'country': 'Fjords (fictional)', 'length_km': 96, 'elevation_gain_m': 860, 'max_altitude_m': 864, 'tunnels': 20, 'viaducts': 12, 'best_months': [6, 7, 8], 'booking_lead_days': 75, 'scenic': 9.2}, {'name': 'Volcano Rim Line', 'country': 'Islands (fictional)', 'length_km': 403, 'elevation_gain_m': 2100, 'max_altitude_m': 1740, 'tunnels': 68, 'viaducts': 41, 'best_months': [12, 1, 2], 'booking_lead_days': 21, 'scenic': 7.9}]}
