
import streamlit as st
import pandas as pd
import requests
from datetime import datetime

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
# STARLIGHT DESIGN
# ==========================================

st.markdown("""
<style>
.stApp {
    background:
        radial-gradient(circle at 15% 20%,
        rgba(55, 75, 130, 0.20), transparent 30%),
        radial-gradient(circle at 85% 80%,
        rgba(75, 55, 130, 0.16), transparent 30%),
        linear-gradient(135deg, #080D1B, #111A30, #090D1A);
    color: #E8EAF6;
}

h1, h2, h3, p, label {
    color: #E8EAF6;
}

[data-testid="stMetric"] {
    background: rgba(25, 36, 65, 0.65);
    border: 1px solid rgba(130, 150, 210, 0.20);
    padding: 18px;
    border-radius: 12px;
}

[data-testid="stMetricValue"] {
    color: #DCE5FF;
}

[data-testid="stSidebar"] {
    background: #0B1224;
    border-right: 1px solid rgba(130, 150, 210, 0.18);
}

.stButton button {
    background: #26385E;
    color: white;
    border: 1px solid #536B9B;
    border-radius: 8px;
}

.stButton button:hover {
    background: #354B78;
    color: white;
    border-color: #829BD0;
}

hr {
    border-color: rgba(150, 165, 210, 0.20);
}
</style>
""", unsafe_allow_html=True)

# ==========================================
# FORMATTING
# ==========================================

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
        number = float(value)
        return "$" + f"{number:.12f}".rstrip("0").rstrip(".")
    except (ValueError, TypeError):
        return "UNKNOWN"


# ==========================================
# MARKET DATA CONNECTION
# ==========================================

def get_market_data(address):

    url = f"https://api.dexscreener.com/token-pairs/v1/solana/{address}"

    try:
        response = requests.get(url, timeout=15)
        response.raise_for_status()

        pairs = response.json()

        if not isinstance(pairs, list) or len(pairs) == 0:
            return {
                "address": address,
                "error": "No trading pairs found"
            }

        # Prefer pairs where the requested token is the base token.
        matching_pairs = [
            pair for pair in pairs
            if pair.get("baseToken", {}).get("address", "").lower()
            == address.lower()
        ]

        available_pairs = matching_pairs if matching_pairs else pairs

        # Select the pair with the greatest reported liquidity.
        best_pair = max(
            available_pairs,
            key=lambda pair: (
                (pair.get("liquidity") or {}).get("usd") or 0
            )
        )

        base_token = best_pair.get("baseToken") or {}

        liquidity_data = best_pair.get("liquidity") or {}
        volume_data = best_pair.get("volume") or {}

        return {
            "name": base_token.get("name") or "Unknown",
            "symbol": base_token.get("symbol") or "Unknown",
            "address": address,
            "price": best_pair.get("priceUsd"),
            "liquidity": liquidity_data.get("usd"),
            "volume": volume_data.get("h24"),
            "market_cap": best_pair.get("marketCap"),
            "pair_count": len(pairs),
            "error": None
        }

    except requests.exceptions.RequestException as error:
        return {
            "address": address,
            "error": f"Connection error: {error}"
        }

    except (ValueError, TypeError, KeyError) as error:
        return {
            "address": address,
            "error": f"Data error: {error}"
        }


# ==========================================
# SIDEBAR NAVIGATION
# ==========================================

st.sidebar.markdown("# 🌌 ATLAS")
st.sidebar.caption("RESEARCH TERMINAL")
st.sidebar.divider()

page = st.sidebar.radio(
    "NAVIGATION",
    [
        "Overview",
        "Watchlist",
        "Risk Analysis",
        "System Status"
    ]
)

st.sidebar.divider()

st.sidebar.caption("DATA PROVIDER")
st.sidebar.write("DexScreener API")
st.sidebar.caption("READ-ONLY MARKET DATA")

refresh = st.sidebar.button(
    "↻ Refresh Market Data",
    use_container_width=True
)

# ==========================================
# LOAD MARKET DATA
# ==========================================

if "market_data" not in st.session_state or refresh:

    with st.spinner("Retrieving market data..."):

        results = []

        for address in ATLAS_ADDRESSES:
            results.append(get_market_data(address))

        st.session_state.market_data = results
        st.session_state.last_updated = datetime.now().strftime(
            "%Y-%m-%d %H:%M:%S"
        )

market_data = st.session_state.market_data

successful = [
    token for token in market_data
    if not token.get("error")
]

failed = [
    token for token in market_data
    if token.get("error")
]

# ==========================================
# PAGE HEADER
# ==========================================

st.title("🌌 ATLAS")
st.caption("ADVANCED TOKEN LOOKUP & ANALYSIS SYSTEM")

st.divider()

# ==========================================
# OVERVIEW
# ==========================================

if page == "Overview":

    st.subheader("Market Overview")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            "WATCHLIST TOKENS",
            len(ATLAS_ADDRESSES)
        )

    with col2:
        st.metric(
            "SUCCESSFUL REQUESTS",
            len(successful)
        )

    with col3:
        st.metric(
            "FAILED REQUESTS",
            len(failed)
        )

    st.divider()

    st.subheader("Token Market Data")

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

    if rows:
        st.dataframe(
            pd.DataFrame(rows),
            use_container_width=True,
            hide_index=True
        )
    else:
        st.warning("No market data is currently available.")

    st.caption(
        "Last retrieved: "
        + st.session_state.last_updated
    )

# ==========================================
# WATCHLIST
# ==========================================

elif page == "Watchlist":

    st.subheader("Token Watchlist")

    st.caption(
        "Market observations retrieved from DexScreener."
    )

    for token in market_data:

        if token.get("error"):
            with st.expander("Unavailable token"):
                st.error(token["error"])
                st.code(token["address"])

        else:
            with st.expander(
                f"{token['name']} ({token['symbol']})"
            ):

                col1, col2 = st.columns(2)

                with col1:
                    st.metric(
                        "PRICE",
                        price_format(token.get("price"))
                    )

                    st.metric(
                        "LIQUIDITY",
                        money(token.get("liquidity"))
                    )

                with col2:
                    st.metric(
                        "24H VOLUME",
                        money(token.get("volume"))
                    )

                    st.metric(
                        "MARKET CAP",
                        money(token.get("market_cap"))
                    )

                st.write(
                    "Trading pairs:",
                    token.get("pair_count", "UNKNOWN")
                )

                st.caption("TOKEN ADDRESS")
                st.code(token["address"])

# ==========================================
# RISK ANALYSIS
# ==========================================

elif page == "Risk Analysis":

    st.subheader("Experimental Risk Research")

    st.warning(
        "These are preliminary data-quality indicators, "
        "not validated risk ratings or predictions. "
        "A missing warning does not mean a token is safe."
    )

    for token in successful:

        warnings = []

        liquidity = token.get("liquidity")
        volume = token.get("volume")

        if liquidity is None:
            warnings.append("Liquidity data unavailable")

        elif liquidity < 2000:
            warnings.append("Very low reported liquidity")

        elif liquidity < 10000:
            warnings.append("Low reported liquidity")

        if volume is None:
            warnings.append("24H volume data unavailable")

        with st.expander(
            f"{token['name']} ({token['symbol']})"
        ):

            if warnings:
                for warning in warnings:
                    st.warning(warning)
            else:
                st.info(
                    "No configured data-quality warnings. "
                    "This is not a safety assessment."
                )

            st.write(
                "Reported liquidity:",
                money(liquidity)
            )

            st.write(
                "Reported 24H volume:",
                money(volume)
            )

    if not successful:
        st.info("No successful token data to analyze.")

# ==========================================
# SYSTEM STATUS
# ==========================================

elif page == "System Status":

    st.subheader("System Status")

    col1, col2 = st.columns(2)

    with col1:
        st.metric(
            "API RESPONSES",
            len(successful)
        )

    with col2:
        st.metric(
            "FAILED REQUESTS",
            len(failed)
        )

    st.divider()

    if successful:
        st.success("Market data connection responding.")
    else:
        st.error("No successful market data responses.")

    st.write("Interface: Online")
    st.write("Data provider: DexScreener")
    st.write("Connection type: Read-only")
    st.write("Watchlist size:", len(ATLAS_ADDRESSES))

    st.caption(
        "Last retrieval: "
        + st.session_state.last_updated
    )

    if failed:
        st.subheader("Connection Issues")

        for token in failed:
            st.error(
                token["address"] + " — " + token["error"]
            )

# ==========================================
# FOOTER
# ==========================================

st.divider()

st.caption(
    "ATLAS v2.1 | Experimental Research Terminal | "
    "Read-only data | Not financial advice"
)
