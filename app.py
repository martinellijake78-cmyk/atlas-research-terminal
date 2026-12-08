import streamlit as st
import pandas as pd
import requests
from datetime import datetime, timezone

# ==========================================
# ATLAS v2.1 | LIVE MARKET MONITOR
# ==========================================

st.set_page_config(
    page_title="ATLAS | Research Terminal",
    page_icon="🌌",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==========================================
# WATCHLIST
# ==========================================

ATLAS_ADDRESSES = [
    "m8CsBfoHgei9aVovLMtLnmxBuNHWvN5QHgQkpEYpump",
    "HDY4Ax49Qy6efNP6katdhVhMN3o578RGP72ju5bCpump",
    "wTeCdUjtqmfDPe1pFaqhmbWhGhKVKnhPPLbaAvjXbit",
    "GfJvYA6jDqSY4KcEYSxrfme4FmzhjcM2RzxhKyDjpump",
    "FptoJXuz6whZMpWe88sjeYDHvQDVeZVe9WPbyGo2pump"
]

# ==========================================
# DESIGN
# ==========================================

st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #070B18, #101A30, #080D1B);
    color: #E8EAF6;
}
[data-testid="stSidebar"] {
    background: #0B1223;
    border-right: 1px solid #263451;
}
h1, h2, h3, p, label {
    color: #E6EAF7 !important;
}
.atlas-subtitle {
    color: #91A1BF;
    letter-spacing: 3px;
    font-size: 11px;
}
.atlas-card {
    background: linear-gradient(145deg, #17233B, #101A2D);
    border: 1px solid #293957;
    border-radius: 12px;
    padding: 20px;
    min-height: 105px;
}
.atlas-label {
    color: #91A1BF;
    font-size: 11px;
    letter-spacing: 2px;
}
.atlas-value {
    color: #F0EDFF;
    font-size: 25px;
    font-weight: 600;
    margin-top: 10px;
}
hr {
    border-color: #263451;
}
</style>
""", unsafe_allow_html=True)

# ==========================================
# DATA ENGINE
# ==========================================

def get_market_data(address):

    url = (
        "https://api.dexscreener.com/"
        f"token-pairs/v1/solana/{address}"
    )

    try:
        response = requests.get(url, timeout=20)
        response.raise_for_status()

        pairs = response.json()

        if not isinstance(pairs, list) or not pairs:
            return {
                "address": address,
                "error": "No trading pairs returned"
            }

        pair = max(
            pairs,
            key=lambda p: (
                (p.get("liquidity") or {}).get("usd") or 0
            )
        )

        token = pair.get("baseToken") or {}
        liquidity = pair.get("liquidity") or {}
        volume = pair.get("volume") or {}

        return {
            "name": token.get("name") or "Unknown",
            "symbol": token.get("symbol") or "Unknown",
            "address": address,
            "price": pair.get("priceUsd"),
            "liquidity": liquidity.get("usd"),
            "volume": volume.get("h24"),
            "market_cap": pair.get("marketCap"),
            "pairs": len(pairs),
            "error": None
        }

    except Exception as error:
        return {
            "address": address,
            "error": str(error)
        }

def money(value):
    if value is None:
        return "UNKNOWN"
    try:
        return f"${float(value):,.2f}"
    except (ValueError, TypeError):
        return "UNKNOWN"


def price_format(value):
    if value is None:
        return "UNKNOWN"
    try:
        return f"${float(value):.12g}"
    except (ValueError, TypeError):
        return "UNKNOWN"



# ==========================================
# SIDEBAR
# ==========================================

with st.sidebar:

    st.markdown("# 🌌 ATLAS")
    st.caption("INTELLIGENCE & RESEARCH TERMINAL")
    st.divider()

    page = st.radio(
        "NAVIGATION",
        [
            "Overview",
            "Watchlist",
            "Risk Analysis",
            "System Status"
        ]
    )

    st.divider()

    st.markdown("**DATA SOURCE**")
    st.caption("DEX Screener API")

    st.markdown("**NETWORK**")
    st.caption("Solana")

    st.markdown("**MODE**")
    st.caption("READ-ONLY RESEARCH")


# ==========================================
# HEADER
# ==========================================

st.markdown(
    '<p class="atlas-subtitle">'
    'INTELLIGENCE • RESEARCH • MONITORING'
    '</p>',
    unsafe_allow_html=True
)

st.title("ATLAS")
st.caption("Digital Asset Research Terminal")
st.divider()


# ==========================================
# LIVE DATA
# ==========================================

if "market_data" not in st.session_state:
    st.session_state.market_data = None

if st.button("↻ REFRESH MARKET DATA"):

    with st.spinner("Retrieving live market observations..."):

        results = []

        for address in ATLAS_ADDRESSES:
            results.append(get_market_data(address))

        st.session_state.market_data = results
        st.session_state.last_updated = datetime.now(
            timezone.utc
        ).strftime("%Y-%m-%d %H:%M:%S UTC")

if st.session_state.market_data is None:

    with st.spinner("Loading initial market observations..."):

        results = []

        for address in ATLAS_ADDRESSES:
            results.append(get_market_data(address))

        st.session_state.market_data = results
        st.session_state.last_updated = datetime.now(
            timezone.utc
        ).strftime("%Y-%m-%d %H:%M:%S UTC")

market_data = st.session_state.market_data

successful = [
    token for token in market_data
    if not token.get("error")
]

failed = len(market_data) - len(successful)


# ==========================================
# OVERVIEW
# ==========================================

if page == "Overview":

    st.subheader("Terminal Overview")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown(f"""
        <div class="atlas-card">
            <div class="atlas-label">WATCHLIST</div>
            <div class="atlas-value">{len(ATLAS_ADDRESSES)}</div>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown(f"""
        <div class="atlas-card">
            <div class="atlas-label">DATA RESPONSES</div>
            <div class="atlas-value">{len(successful)}</div>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown(f"""
        <div class="atlas-card">
            <div class="atlas-label">FAILED REQUESTS</div>
            <div class="atlas-value">{failed}</div>
        </div>
        """, unsafe_allow_html=True)

    st.divider()

    st.subheader("Live Market Watchlist")

rows = []

for token in successful:
    rows.append({
        "Name": token["name"],
        "Symbol": token["symbol"],
        "Price": price_format(token.get("price")),
        "Liquidity": money(token.get("liquidity")),
        "24H Volume": money(token.get("volume")),
        "Market Cap": money(token.get("market_cap"))
    })

st.dataframe(
    pd.DataFrame(rows),
    use_container_width=True,
    hide_index=True
)

st.caption(
    "Last retrieved: "
    + st.session_state.last_updated
)

    rows = []

    for token in successful:

        rows.append({
            "Name": token["name"],
            "Symbol": token["symbol"],
            rows.append({
    "Name": token["name"],
    "Symbol": token["symbol"],
    "Price": price_format(token.get("price")),
    "Liquidity": money(token.get("liquidity")),
    "24H Volume": money(token.get("volume")),
    "Market Cap": money(token.get("market_cap"))
})

    st.dataframe(
        pd.DataFrame(rows),
        use_container_width=True,
        hide_index=True
    )

    st.caption(
        "Last retrieved: "
        + st.session_state.last_updated
    )

    st.info(
        "Market observations are provided by DEX Screener. "
        "Missing data is displayed as UNKNOWN, not zero."
    )


# ==========================================
# WATCHLIST
# ==========================================

elif page == "Watchlist":

    st.subheader("Token Watchlist")

    for token in market_data:

        if token.get("error"):
            with st.expander("Unavailable market data"):
                st.write("Address:", token["address"])
                st.warning(token["error"])
            continue

        with st.expander(
            f"{token['name']} ({token['symbol']})",
            expanded=True
        ):

            c1, c2, c3 = st.columns(3)

            c1.metric(
                "PRICE USD",
                money(token.get("price"))
            )

            c2.metric(
                "LIQUIDITY",
                money(token.get("liquidity"))
            )

            c3.metric(
                "24H VOLUME",
                money(token.get("volume"))
            )

            st.write(
                "Market Cap:",
                money(token.get("market_cap"))
            )

            st.write(
                "Trading Pairs:",
                token.get("pairs", "UNKNOWN")
            )

            st.caption(
                "Token address: " + token["address"]
            )

    st.caption(
        "Last retrieved: " + st.session_state.last_updated
    )


# ==========================================
# RISK ANALYSIS
# ==========================================

elif page == "Risk Analysis":

    st.subheader("Research & Risk Analysis")

    st.warning(
        "Risk indicators are experimental research signals. "
        "They are not validated predictions or guarantees of token safety."
    )

    risk_rows = []

    for token in successful:

        liquidity = token.get("liquidity")
        volume = token.get("volume")

        signals = []

        if liquidity is None:
            signals.append("Missing liquidity data")

        elif liquidity < 2000:
            signals.append("Very low reported liquidity")

        elif liquidity < 10000:
            signals.append("Low reported liquidity")

        if volume is None:
            signals.append("Missing volume data")

        if not signals:
            signals.append("No configured warning")

        risk_rows.append({
            "Name": token["name"],
            "Symbol": token["symbol"],
            "Liquidity": money(liquidity),
            "24H Volume": money(volume),
            "Research Signals": "; ".join(signals)
        })

    st.dataframe(
        pd.DataFrame(risk_rows),
        use_container_width=True,
        hide_index=True
    )


# ==========================================
# SYSTEM STATUS
# ==========================================

elif page == "System Status":

    st.subheader("System Diagnostics")

    st.markdown("🟢 Interface: Online")
    st.markdown("🟢 Market data engine: Responding")
    st.markdown(
        "🟢 Successful responses: " + str(len(successful))
    )
    st.markdown(
        "🟡 Failed responses: " + str(failed)
    )
    st.markdown("🟢 Network: Solana")
    st.markdown("🟢 Data provider: DEX Screener")

    st.divider()

    st.write(
        "Last retrieval:",
        st.session_state.last_updated
    )

    st.caption("ATLAS v2.1 · READ-ONLY RESEARCH PROTOTYPE")


# ==========================================
# FOOTER
# ==========================================

st.divider()

st.caption(
    "ATLAS · OBSERVE. ANALYZE. UNDERSTAND."
)

