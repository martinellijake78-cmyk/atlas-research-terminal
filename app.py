
import streamlit as st
import pandas as pd
import requests
from datetime import datetime, timezone

# ==========================================
# ATLAS v2.2 — RESEARCH & DISCOVERY TERMINAL
# ==========================================

st.set_page_config(
    page_title="ATLAS | Research Terminal",
    page_icon="🌌",
    layout="wide"
)

# ==========================================
# CONFIGURATION
# ==========================================

API_BASE = "https://api.dexscreener.com"

ATLAS_ADDRESSES = [
    "m8CsBfoHgei9aVovLMtLnmxBuNHWvN5QHgQkpEYpump",
    "HDY4Ax49Qy6efNP6katdhVhMN3o578RGP72ju5bCpump",
    "wTeCdUjtqmfDPe1pFaqhmbWhGhKVKnhPPLbaAvjXbit",
    "GfJvYA6jDqSY4KcEYSxrfme4FmzhjcM2RzxhKyDjpump",
    "FptoJXuz6whZMpWe88sjeYDHvQDVeZVe9WPbyGo2pump"
]

MAX_DISCOVERED = 25
REQUEST_TIMEOUT = 15

# ==========================================
# DESIGN
# ==========================================

st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #080D1B, #111A30, #090D1A);
    color: #E8EAF6;
}
h1, h2, h3, p, label {
    color: #E6EAF5;
}
.atlas-card {
    background: rgba(20, 31, 55, 0.85);
    border: 1px solid rgba(130, 150, 200, 0.20);
    border-radius: 12px;
    padding: 18px;
    margin-bottom: 10px;
}
.atlas-label {
    color: #9AA9C8;
    font-size: 12px;
    letter-spacing: 2px;
}
.atlas-value {
    color: #F1F4FF;
    font-size: 25px;
    font-weight: 700;
}
.atlas-muted {
    color: #9AA9C8;
}
div.stButton > button {
    border-radius: 8px;
    border: 1px solid #52658E;
    background: #172442;
    color: white;
}
div.stButton > button:hover {
    border-color: #91A9E8;
    color: white;
}
</style>
""", unsafe_allow_html=True)

# ==========================================
# SESSION STORAGE
# ==========================================

if "discovered_tokens" not in st.session_state:
    st.session_state.discovered_tokens = {}

if "market_data" not in st.session_state:
    st.session_state.market_data = {}

if "api_errors" not in st.session_state:
    st.session_state.api_errors = []

if "last_refresh" not in st.session_state:
    st.session_state.last_refresh = None

if "refresh_count" not in st.session_state:
    st.session_state.refresh_count = 0

# ==========================================
# FORMATTING
# ==========================================

def safe_number(value):
    try:
        if value is None:
            return None
        return float(value)
    except (ValueError, TypeError):
        return None


def money(value):
    number = safe_number(value)
    if number is None:
        return "UNKNOWN"
    return f"${number:,.2f}"


def price_format(value):
    number = safe_number(value)
    if number is None:
        return "UNKNOWN"
    return "$" + f"{number:.12f}".rstrip("0").rstrip(".")


def short_address(address):
    if not address:
        return "Unknown"
    return address[:7] + "..." + address[-5:]


# ==========================================
# TOKEN DISCOVERY
# ==========================================

def discover_latest_tokens():
    url = f"{API_BASE}/token-profiles/latest/v1"

    response = requests.get(url, timeout=REQUEST_TIMEOUT)
    response.raise_for_status()

    profiles = response.json()

    discovered = {}
    seen = set()

    for token in profiles:
        if token.get("chainId") != "solana":
            continue

        address = token.get("tokenAddress")

        if not address or address in seen:
            continue

        seen.add(address)

        discovered[address] = {
            "address": address,
            "description": token.get(
                "description", "No description available"
            ),
            "url": token.get("url", ""),
            "discovered_at": datetime.now(
                timezone.utc
            ).strftime("%Y-%m-%d %H:%M UTC")
        }

    return discovered


# ==========================================
# MARKET DATA
# ==========================================

def get_market_data(addresses):
    if not addresses:
        return {}

    # DexScreener supports up to 30 token addresses
    # in one batch request.
    addresses = addresses[:30]

    address_string = ",".join(addresses)

    url = (
        f"{API_BASE}/tokens/v1/solana/"
        f"{address_string}"
    )

    response = requests.get(url, timeout=REQUEST_TIMEOUT)
    response.raise_for_status()

    pairs = response.json()

    if not isinstance(pairs, list):
        return {}

    results = {}

    for pair in pairs:
        base = pair.get("baseToken", {})
        address = base.get("address")

        if not address:
            continue

        liquidity = safe_number(
            pair.get("liquidity", {}).get("usd")
        )

        existing = results.get(address)

        existing_liquidity = (
            existing.get("liquidity")
            if existing else None
        )

        # Keep the pair with the highest known liquidity.
        if existing and (
            liquidity is None
            or (
                existing_liquidity is not None
                and liquidity <= existing_liquidity
            )
        ):
            continue

        results[address] = {
            "name": base.get("name", "Unknown"),
            "symbol": base.get("symbol", "UNKNOWN"),
            "address": address,
            "price": safe_number(pair.get("priceUsd")),
            "liquidity": liquidity,
            "volume": safe_number(
                pair.get("volume", {}).get("h24")
            ),
            "market_cap": safe_number(
                pair.get("marketCap")
                or pair.get("fdv")
            ),
            "pair_count": 1,
            "pair_url": pair.get("url", ""),
            "pair_created": pair.get("pairCreatedAt")
        }

    return results


# ==========================================
# DATA QUALITY CHECKS
# ==========================================

def analyze_token(token):
    warnings = []

    if token.get("price") is None:
        warnings.append("Price unavailable")

    if token.get("liquidity") is None:
        warnings.append("Liquidity unavailable")
    elif token["liquidity"] < 2000:
        warnings.append("Very low reported liquidity")
    elif token["liquidity"] < 10000:
        warnings.append("Low reported liquidity")

    if token.get("volume") is None:
        warnings.append("24h volume unavailable")

    if token.get("market_cap") is None:
        warnings.append("Market cap unavailable")

    if not warnings:
        status = "NO CONFIGURED WARNINGS"
    else:
        status = "REVIEW DATA"

    return {
        "status": status,
        "warnings": warnings,
        "warning_count": len(warnings)
    }


# ==========================================
# REFRESH ENGINE
# ==========================================

def refresh_atlas():
    errors = []

    # Feed A: recently published token profiles
    try:
        latest = discover_latest_tokens()

        for address, details in latest.items():
            if address not in st.session_state.discovered_tokens:
                st.session_state.discovered_tokens[address] = details

    except Exception as error:
        errors.append(f"Discovery feed: {error}")

    # Feed B: existing watchlist + discovered addresses
    discovered_addresses = list(
        st.session_state.discovered_tokens.keys()
    )[:MAX_DISCOVERED]

    all_addresses = list(dict.fromkeys(
        ATLAS_ADDRESSES + discovered_addresses
    ))

    try:
        market = get_market_data(all_addresses)
        st.session_state.market_data = market

    except Exception as error:
        errors.append(f"Market data feed: {error}")

    st.session_state.api_errors = errors
    st.session_state.last_refresh = datetime.now(
        timezone.utc
    ).strftime("%Y-%m-%d %H:%M:%S UTC")

    st.session_state.refresh_count += 1


# ==========================================
# SIDEBAR
# ==========================================

st.sidebar.title("🌌 ATLAS")
st.sidebar.caption("RESEARCH TERMINAL v2.2")

page = st.sidebar.radio(
    "NAVIGATION",
    [
        "Overview",
        "Discovery",
        "Watchlist",
        "Data Quality",
        "System Status"
    ]
)

st.sidebar.divider()

if st.sidebar.button("REFRESH ATLAS", use_container_width=True):
    with st.spinner("Scanning discovery feed and refreshing market data..."):
        refresh_atlas()
    st.rerun()

st.sidebar.caption(
    "Read-only research system"
)

# First-load refresh
if st.session_state.last_refresh is None:
    with st.spinner("Initializing ATLAS..."):
        refresh_atlas()

# ==========================================
# PREPARE DATA
# ==========================================

market_data = st.session_state.market_data
discovered = st.session_state.discovered_tokens

watchlist_tokens = [
    market_data[address]
    for address in ATLAS_ADDRESSES
    if address in market_data
]

discovered_tokens = [
    market_data[address]
    for address in discovered
    if address in market_data
]

all_tokens = list(market_data.values())

# ==========================================
# HEADER
# ==========================================

st.title("🌌 ATLAS")
st.caption(
    "AUTONOMOUS TOKEN DISCOVERY • MARKET MONITORING • RESEARCH"
)

st.divider()

# ==========================================
# OVERVIEW
# ==========================================

if page == "Overview":

    st.subheader("Research Overview")

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.markdown(f"""
        <div class="atlas-card">
            <div class="atlas-label">WATCHLIST TOKENS</div>
            <div class="atlas-value">{len(ATLAS_ADDRESSES)}</div>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown(f"""
        <div class="atlas-card">
            <div class="atlas-label">DISCOVERED PROFILES</div>
            <div class="atlas-value">{len(discovered)}</div>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown(f"""
        <div class="atlas-card">
            <div class="atlas-label">MARKET DATA FOUND</div>
            <div class="atlas-value">{len(market_data)}</div>
        </div>
        """, unsafe_allow_html=True)

    with col4:
        st.markdown(f"""
        <div class="atlas-card">
            <div class="atlas-label">API ERRORS</div>
            <div class="atlas-value">{len(st.session_state.api_errors)}</div>
        </div>
        """, unsafe_allow_html=True)

    st.subheader("Watchlist Market Snapshot")

    if watchlist_tokens:
        rows = []

        for token in watchlist_tokens:
            rows.append({
                "TOKEN": token["name"],
                "SYMBOL": token["symbol"],
                "PRICE": price_format(token["price"]),
                "LIQUIDITY": money(token["liquidity"]),
                "24H VOLUME": money(token["volume"]),
                "MARKET CAP": money(token["market_cap"])
            })

        st.dataframe(
            pd.DataFrame(rows),
            use_container_width=True,
            hide_index=True
        )
    else:
        st.info("No watchlist market data is available yet.")

    st.caption(
        f"Last refresh: {st.session_state.last_refresh or 'Not refreshed'}"
    )

# ==========================================
# DISCOVERY
# ==========================================

elif page == "Discovery":

    st.subheader("New Token Discovery")

    st.write(
        "ATLAS checks the latest published token profiles "
        "and collects Solana addresses it has not seen before."
    )

    st.warning(
        "This feed is not a complete list of newly created tokens. "
        "A published profile does not mean a token is verified or trustworthy."
    )

    st.metric(
        "Unique profiles remembered this session",
        len(discovered)
    )

    if discovered:
        rows = []

        for address, details in discovered.items():
            token = market_data.get(address, {})

            rows.append({
                "NAME": token.get("name", "Market data unavailable"),
                "SYMBOL": token.get("symbol", "UNKNOWN"),
                "ADDRESS": short_address(address),
                "PRICE": price_format(token.get("price")),
                "LIQUIDITY": money(token.get("liquidity")),
                "24H VOLUME": money(token.get("volume")),
                "DISCOVERED": details["discovered_at"]
            })

        st.dataframe(
            pd.DataFrame(rows),
            use_container_width=True,
            hide_index=True
        )

        with st.expander("View discovered token addresses"):
            for address, details in discovered.items():
                st.code(address)
                if details.get("description"):
                    st.caption(details["description"])
                if details.get("url"):
                    st.markdown(
                        f"[View profile]({details['url']})"
                    )
    else:
        st.info(
            "No profiles have been collected yet. "
            "Use REFRESH ATLAS to check the discovery feed."
        )

# ==========================================
# WATCHLIST
# ==========================================

elif page == "Watchlist":

    st.subheader("Existing Token Watchlist")

    for address in ATLAS_ADDRESSES:
        token = market_data.get(address)

        with st.expander(
            token["name"] if token else short_address(address),
            expanded=False
        ):
            st.write("**TOKEN ADDRESS**")
            st.code(address)

            if not token:
                st.warning("Market data unavailable.")
                continue

            col1, col2 = st.columns(2)

            with col1:
                st.write("**PRICE**")
                st.code(price_format(token["price"]))

                st.metric(
                    "LIQUIDITY",
                    money(token["liquidity"])
                )

            with col2:
                st.metric(
                    "24H VOLUME",
                    money(token["volume"])
                )

                st.metric(
                    "MARKET CAP",
                    money(token["market_cap"])
                )

            if token.get("pair_url"):
                st.markdown(
                    f"[View market pair]({token['pair_url']})"
                )

# ==========================================
# DATA QUALITY
# ==========================================

elif page == "Data Quality":

    st.subheader("Research Data Quality")

    st.caption(
        "These checks identify missing or limited data. "
        "They do not predict price movements or establish token safety."
    )

    if not all_tokens:
        st.info("No market data available.")
    else:
        for token in all_tokens:
            report = analyze_token(token)

            with st.expander(
                f"{token['name']} — {report['status']}"
            ):
                st.write("**SYMBOL:**", token["symbol"])
                st.write("**ADDRESS:**")
                st.code(token["address"])

                if report["warnings"]:
                    for warning in report["warnings"]:
                        st.warning(warning)
                else:
                    st.success("No configured data warnings.")

# ==========================================
# SYSTEM STATUS
# ==========================================

elif page == "System Status":

    st.subheader("System Status")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            "MARKET DATA RECORDS",
            len(market_data)
        )

    with col2:
        st.metric(
            "DISCOVERY RECORDS",
            len(discovered)
        )

    with col3:
        st.metric(
            "REFRESH COUNT",
            st.session_state.refresh_count
        )

    st.divider()

    if st.session_state.api_errors:
        st.error("Some API requests failed.")

        for error in st.session_state.api_errors:
            st.write(f"- {error}")
    else:
        st.success("No API errors reported on the latest refresh.")

    st.write(
        "**Last refresh:**",
        st.session_state.last_refresh or "Not refreshed"
    )

    st.write("**Network:** DexScreener API")
    st.write("**Chain:** Solana")
    st.write("**Mode:** Read-only")
    st.write("**Automatic trading:** Disabled")
    st.write("**Discovery history:** Current app session")

    st.divider()

    st.caption(
        "ATLAS is an experimental research project. "
        "Data may be incomplete, delayed, or inaccurate. "
        "No status or warning label guarantees safety."
    )

# ==========================================
# FOOTER
# ==========================================

st.divider()

st.caption(
    "ATLAS v2.2 | Research & Discovery Terminal | "
    "Read-only educational software"
)
