# =================================
# ATLAS - SCOUT v0.1
# =================================

print("================================")
print("          ATLAS SYSTEM")
print("================================")

print("Initializing Scout...")

scout_status = "ONLINE"

print("Scout Status:", scout_status)
print("Environment: Google Colab")
print("Mode: Research Prototype")
print("Network: Not Connected")

print("================================")
print("ATLAS INITIALIZATION COMPLETE")
print("================================")

# =================================
# ATLAS SCOUT v0.2
# DATA READER
# =================================

import pandas as pd

# Fictional sample dataset
data = {
    "Token": ["MOONX", "STARX", "NOVA", "ORBIT", "LUMEN"],
    "Market_Cap": [450000, 820000, 120000, 650000, 300000],
    "Liquidity": [85000, 120000, 30000, 95000, 60000],
    "Volume_24h": [120000, 250000, 45000, 180000, 90000]
}

# Organize the data
df = pd.DataFrame(data)

# Display the dataset
print("========== SCOUT DATA REPORT ==========")
print(df.to_string(index=False))

print("\nTotal Records:", len(df))
print("Columns:", len(df.columns))

print("\n========== DATA READER STATUS ==========")
print("Dataset successfully loaded.")
print("Scout Data Reader: ONLINE")


# =================================
# ATLAS SCOUT v0.3
# DATA QUALITY ANALYZER
# =================================

print("================================")
print("       SCOUT DATA ANALYSIS")
print("================================")

# 1. Check for missing information
missing_data = df.isnull().sum()

# 2. Check for duplicate records
duplicates = df.duplicated().sum()

# 3. Check for invalid negative values
numeric_columns = [
    "Market_Cap",
    "Liquidity",
    "Volume_24h"
]

negative_values = (df[numeric_columns] < 0).sum()

# 4. Calculate basic statistics
print("\n--- DATASET SUMMARY ---")
print("Total Tokens:", len(df))
print("Average Market Cap:", df["Market_Cap"].mean())
print("Average Liquidity:", df["Liquidity"].mean())
print("Average 24h Volume:", df["Volume_24h"].mean())

# 5. Display data quality checks
print("\n--- QUALITY CHECKS ---")

print("\nMissing Information:")
print(missing_data)

print("\nDuplicate Records:", duplicates)

print("\nNegative Values:")
print(negative_values)

# 6. Final status
if missing_data.sum() == 0 and duplicates == 0 and negative_values.sum() == 0:
    print("\nSCOUT RESULT: DATA QUALITY CHECK PASSED")
else:
    print("\nSCOUT RESULT: DATA NEEDS REVIEW")

print("\nSCOUT v0.3 ANALYSIS COMPLETE")



# =================================
# ATLAS SCOUT v0.4
# ANOMALY DETECTION
# =================================

print("================================")
print("       SCOUT ANOMALY SCAN")
print("================================")

# Create a separate demonstration dataset
# Original dataset remains unchanged
demo_df = df.copy()

# Insert one fictional unusual value
demo_df.loc[
    demo_df["Token"] == "STARX",
    "Volume_24h"
] = 900000

# Calculate statistical boundaries using IQR
Q1 = demo_df["Volume_24h"].quantile(0.25)
Q3 = demo_df["Volume_24h"].quantile(0.75)

IQR = Q3 - Q1

lower_limit = Q1 - (1.5 * IQR)
upper_limit = Q3 + (1.5 * IQR)

print("\n--- VOLUME ANALYSIS ---")
print("Lower boundary:", lower_limit)
print("Upper boundary:", upper_limit)

# Identify unusual values
anomalies = demo_df[
    (demo_df["Volume_24h"] < lower_limit) |
    (demo_df["Volume_24h"] > upper_limit)
]

print("\n--- ANOMALY REPORT ---")

if len(anomalies) > 0:
    for _, token in anomalies.iterrows():
        print(
            "Unusual value detected:",
            token["Token"],
            "| Volume:",
            token["Volume_24h"]
        )
else:
    print("No statistical anomalies detected.")

print("\nRecords examined:", len(demo_df))
print("Anomalies detected:", len(anomalies))

print("\nSCOUT v0.4 SCAN COMPLETE")



# ==========================================
# ATLAS SCOUT v0.5
# UNIFIED SCANNER
# ==========================================

def run_scout(data):

    print("================================")
    print("       ATLAS UNIFIED SCANNER")
    print("================================")

    # 1. Dataset overview
    print("\n--- DATASET OVERVIEW ---")
    print("Records:", len(data))
    print("Columns:", len(data.columns))

    # 2. Data quality checks
    print("\n--- DATA QUALITY ---")

    missing = data.isnull().sum().sum()
    duplicates = data.duplicated().sum()

    numeric_columns = [
        "Market_Cap",
        "Liquidity",
        "Volume_24h"
    ]

    negative = (data[numeric_columns] < 0).sum().sum()

    print("Missing values:", missing)
    print("Duplicate records:", duplicates)
    print("Negative values:", negative)

    # 3. Statistical anomaly detection
    print("\n--- ANOMALY DETECTION ---")

    volume = data["Volume_24h"]

    q1 = volume.quantile(0.25)
    q3 = volume.quantile(0.75)
    iqr = q3 - q1

    lower = q1 - (1.5 * iqr)
    upper = q3 + (1.5 * iqr)

    anomalies = data[
        (volume < lower) | (volume > upper)
    ]

    print("Unusual records:", len(anomalies))

    for _, token in anomalies.iterrows():
        print("Flagged:", token["Token"])

    # 4. Overall data quality status
    print("\n--- FINAL REPORT ---")

    if missing == 0 and duplicates == 0 and negative == 0:
        print("DATA QUALITY: PASSED")
    else:
        print("DATA QUALITY: NEEDS REVIEW")

    print("Anomaly flags:", len(anomalies))

    print("\nSCOUT v0.5 SCAN COMPLETE")
    print("================================")


# Run the unified scanner
run_scout(df)



# ==========================================
# ATLAS SCOUT v0.6
# TOKEN RESEARCH ENGINE
# ==========================================

def research_tokens(data):

    print("====================================")
    print("      ATLAS TOKEN RESEARCH ENGINE")
    print("====================================")

    results = []

    for _, token in data.iterrows():

        name = token["Token"]
        market_cap = token["Market_Cap"]
        liquidity = token["Liquidity"]
        volume = token["Volume_24h"]

        # Calculate market ratios safely
        liquidity_ratio = (
            liquidity / market_cap
            if market_cap > 0 else 0
        )

        volume_ratio = (
            volume / market_cap
            if market_cap > 0 else 0
        )

        # Research flags
        flags = []

        if market_cap <= 0:
            flags.append("INVALID MARKET CAP")

        if liquidity_ratio < 0.10:
            flags.append("LOW LIQUIDITY RATIO")

        if volume_ratio > 1.0:
            flags.append("UNUSUAL VOLUME RATIO")

        if not flags:
            flags.append("NO BASIC FLAGS")

        # Store token profile
        results.append({
            "Token": name,
            "Market Cap": market_cap,
            "Liquidity": liquidity,
            "24h Volume": volume,
            "Liquidity Ratio": round(liquidity_ratio * 100, 2),
            "Volume Ratio": round(volume_ratio * 100, 2),
            "Research Flags": ", ".join(flags)
        })

    # Create research report
    report = pd.DataFrame(results)

    print("\n--- TOKEN RESEARCH PROFILES ---")

    for _, token in report.iterrows():

        print("\nTOKEN:", token["Token"])
        print("Market Cap:", token["Market Cap"])
        print("Liquidity:", token["Liquidity"])
        print("24h Volume:", token["24h Volume"])
        print("Liquidity Ratio:", token["Liquidity Ratio"], "%")
        print("Volume Ratio:", token["Volume Ratio"], "%")
        print("Flags:", token["Research Flags"])

    print("\n====================================")
    print("TOKENS ANALYZED:", len(report))
    print("RESEARCH COMPLETE")
    print("====================================")

    return report


# Launch Scout Research Engine
research_report = research_tokens(df)



# ==========================================
# ATLAS SCOUT v0.7
# SOLANA DATA CONNECTION TEST
# ==========================================

import requests

print("================================")
print(" ATLAS MARKET DATA CONNECTION")
print("================================")

# Wrapped SOL address for connection testing
token_address = "So11111111111111111111111111111111111111112"

url = (
    "https://api.dexscreener.com/token-pairs/v1/"
    f"solana/{token_address}"
)

try:
    response = requests.get(url, timeout=15)
    response.raise_for_status()

    pairs = response.json()

    print("\nConnection: SUCCESS")
    print("Network: Solana")
    print("Pools received:", len(pairs))

    for pair in pairs[:3]:

        base = pair.get("baseToken", {})
        quote = pair.get("quoteToken", {})
        liquidity = pair.get("liquidity") or {}
        volume = pair.get("volume") or {}

        print("\n------------------------")
        print("Token:", base.get("symbol"))
        print("Quote:", quote.get("symbol"))
        print("Price USD:", pair.get("priceUsd"))
        print("Liquidity USD:", liquidity.get("usd"))
        print("24h Volume:", volume.get("h24"))
        print("Market Cap:", pair.get("marketCap"))

    print("\nSCOUT v0.7 CONNECTION TEST COMPLETE")

except requests.exceptions.RequestException as error:
    print("Connection failed:", error)

except (ValueError, TypeError) as error:
    print("Data processing error:", error)



# ==========================================
# ATLAS SCOUT v0.8
# SOLANA TOKEN DISCOVERY ENGINE
# ==========================================

import requests

print("====================================")
print(" ATLAS TOKEN DISCOVERY ENGINE")
print("====================================")

# 1. Retrieve latest token profiles
profile_url = (
    "https://api.dexscreener.com/token-profiles/latest/v1"
)

try:
    response = requests.get(profile_url, timeout=15)
    response.raise_for_status()

    profiles = response.json()

    # 2. Keep Solana profiles only
    solana_tokens = [
        token for token in profiles
        if token.get("chainId") == "solana"
        and token.get("tokenAddress")
    ]

    # 3. Remove duplicate addresses
    unique_tokens = {}
    for token in solana_tokens:
        unique_tokens[token["tokenAddress"]] = token

    discovered = list(unique_tokens.values())[:5]

    print("\nDISCOVERY CONNECTION: SUCCESS")
    print("Solana profiles found:", len(solana_tokens))
    print("Unique profiles selected:", len(discovered))

    # 4. Retrieve market data for selected tokens
    for token in discovered:

        address = token["tokenAddress"]

        market_url = (
            "https://api.dexscreener.com/token-pairs/v1/"
            f"solana/{address}"
        )

        market_response = requests.get(
            market_url, timeout=15
        )
        market_response.raise_for_status()

        pools = market_response.json()

        print("\n================================")
        print("TOKEN:", address)
        print("================================")

        if not pools:
            print("No pool data available.")
            continue

        # Display one pool record for research
        pair = pools[0]

        base = pair.get("baseToken", {})
        liquidity = pair.get("liquidity") or {}
        volume = pair.get("volume") or {}

        print("Name:", base.get("name"))
        print("Symbol:", base.get("symbol"))
        print("Price USD:", pair.get("priceUsd"))
        print("Liquidity USD:", liquidity.get("usd"))
        print("24h Volume:", volume.get("h24"))
        print("Market Cap:", pair.get("marketCap"))

    print("\nSCOUT v0.8 DISCOVERY COMPLETE")

except requests.exceptions.RequestException as error:
    print("\nCONNECTION ERROR:", error)

except (ValueError, TypeError, KeyError) as error:
    print("\nDATA PROCESSING ERROR:", error)



# ==========================================
# ATLAS SCOUT v0.9
# TOKEN RISK ANALYSIS ENGINE
# ==========================================

import requests

print("====================================")
print(" ATLAS RISK ANALYSIS ENGINE")
print("====================================")

# Prototype screening thresholds
MIN_LIQUIDITY = 10000
CRITICAL_LIQUIDITY = 2000
HIGH_VOLUME_RATIO = 5

profile_url = (
    "https://api.dexscreener.com/token-profiles/latest/v1"
)

try:
    response = requests.get(profile_url, timeout=15)
    response.raise_for_status()

    profiles = response.json()

    tokens = [
        p for p in profiles
        if p.get("chainId") == "solana"
        and p.get("tokenAddress")
    ]

    unique_tokens = {
        p["tokenAddress"]: p for p in tokens
    }

    selected = list(unique_tokens.values())[:5]

    print("\nTokens selected:", len(selected))

    for token in selected:

        address = token["tokenAddress"]

        url = (
            "https://api.dexscreener.com/token-pairs/v1/"
            f"solana/{address}"
        )

        try:
            result = requests.get(url, timeout=15)
            result.raise_for_status()

            pools = result.json()

            print("\n================================")
            print("SCOUT RISK REPORT")
            print("================================")

            if not pools:
                print("STATUS: YELLOW")
                print("WARNING: No pool information available")
                continue

            # Select pool with greatest reported liquidity
            def liquidity_value(pool):
                liquidity = pool.get("liquidity") or {}
                return liquidity.get("usd") or 0

            pair = max(pools, key=liquidity_value)

            base = pair.get("baseToken") or {}
            liquidity = pair.get("liquidity") or {}
            volume = pair.get("volume") or {}

            liq = liquidity.get("usd")
            vol = volume.get("h24")
            price = pair.get("priceUsd")
            market_cap = pair.get("marketCap")

            warnings = []

            # Check required data
            if liq is None:
                warnings.append("Liquidity data missing")

            if vol is None:
                warnings.append("Volume data missing")

            if price is None:
                warnings.append("Price data missing")

            if market_cap is None:
                warnings.append("Market cap data missing")

            # Liquidity screening
            if liq is not None:

                if liq < CRITICAL_LIQUIDITY:
                    warnings.append("CRITICALLY LOW LIQUIDITY")

                elif liq < MIN_LIQUIDITY:
                    warnings.append("Low liquidity")

            # Volume screening
            if liq is not None and vol is not None and liq > 0:

                ratio = vol / liq

                if ratio > HIGH_VOLUME_RATIO:
                    warnings.append("Unusually high volume/liquidity ratio")

            # Classification
            if liq is not None and liq < CRITICAL_LIQUIDITY:
                status = "RED"

            elif warnings:
                status = "YELLOW"

            else:
                status = "GREEN"

            # Report
            print("Token:", base.get("name"))
            print("Symbol:", base.get("symbol"))
            print("Price USD:", price)
            print("Liquidity USD:", liq)
            print("24h Volume:", vol)
            print("Market Cap:", market_cap)

            print("\nRISK SCREENING:", status)

            if warnings:
                for warning in warnings:
                    print("WARNING:", warning)
            else:
                print("No configured warnings detected.")

        except requests.exceptions.RequestException as error:
            print("TOKEN CONNECTION ERROR:", error)

    print("\nSCOUT v0.9 ANALYSIS COMPLETE")

except requests.exceptions.RequestException as error:
    print("\nCONNECTION ERROR:", error)

except (ValueError, TypeError, KeyError) as error:
    print("\nDATA PROCESSING ERROR:", error)



# ==========================================
# ATLAS SCOUT v0.9.1
# IMPROVED RESEARCH REPORTS
# ==========================================

import requests

print("=" * 45)
print("       ATLAS SCOUT RESEARCH CENTER")
print("=" * 45)

profile_url = (
    "https://api.dexscreener.com/token-profiles/latest/v1"
)

try:
    response = requests.get(profile_url, timeout=15)
    response.raise_for_status()

    profiles = response.json()

    tokens = [
        p for p in profiles
        if p.get("chainId") == "solana"
        and p.get("tokenAddress")
    ]

    unique_tokens = {
        p["tokenAddress"]: p for p in tokens
    }

    selected = list(unique_tokens.values())[:5]

    reports = []

    for token in selected:

        address = token["tokenAddress"]

        url = (
            "https://api.dexscreener.com/token-pairs/v1/"
            f"solana/{address}"
        )

        result = requests.get(url, timeout=15)
        result.raise_for_status()

        pools = result.json()

        if not pools:
            reports.append({
                "name": "Unknown",
                "symbol": "N/A",
                "status": "YELLOW",
                "warnings": ["No pool data available"]
            })
            continue

        # Select pool with highest reported liquidity
        pair = max(
            pools,
            key=lambda p: (
                (p.get("liquidity") or {}).get("usd") or 0
            )
        )

        base = pair.get("baseToken") or {}
        liquidity = pair.get("liquidity") or {}
        volume = pair.get("volume") or {}

        liq = liquidity.get("usd")
        vol = volume.get("h24")
        price = pair.get("priceUsd")
        market_cap = pair.get("marketCap")

        warnings = []

        # Data completeness
        missing = []

        for field, value in [
            ("Liquidity", liq),
            ("24h volume", vol),
            ("Price", price),
            ("Market cap", market_cap)
        ]:
            if value is None:
                missing.append(field)

        if missing:
            warnings.append(
                "Missing data: " + ", ".join(missing)
            )

        # Liquidity screening
        if liq is not None:

            if liq < 2000:
                warnings.append("Critically low liquidity")

            elif liq < 10000:
                warnings.append("Low liquidity")

        # Volume ratio screening
        if (
            liq is not None
            and vol is not None
            and liq > 0
        ):
            ratio = vol / liq

            if ratio > 5:
                warnings.append(
                    f"High volume/liquidity ratio: {ratio:.2f}"
                )

        # Research classification
        if liq is not None and liq < 2000:
            status = "RED"

        elif warnings:
            status = "YELLOW"

        else:
            status = "GREEN"

        if len(missing) >= 2:
            confidence = "LOW"
        elif missing:
            confidence = "LIMITED"
        else:
            confidence = "BETTER DATA COVERAGE"

        reports.append({
            "name": base.get("name") or "Unknown",
            "symbol": base.get("symbol") or "N/A",
            "price": price,
            "liquidity": liq,
            "volume": vol,
            "market_cap": market_cap,
            "status": status,
            "confidence": confidence,
            "warnings": warnings
        })

    # FINAL RESEARCH REPORT
    print("\nTOKENS ANALYZED:", len(reports))

    for i, report in enumerate(reports, 1):

        print("\n" + "-" * 45)
        print(f"RESEARCH REPORT #{i}")
        print("-" * 45)

        for field in [
            "name", "symbol", "price",
            "liquidity", "volume", "market_cap"
        ]:
            print(f"{field.upper()}: {report.get(field, 'N/A')}")

        print("RISK STATUS:", report["status"])
        print("DATA CONFIDENCE:", report["confidence"])

        if report["warnings"]:
            for warning in report["warnings"]:
                print("WARNING:", warning)
        else:
            print("No configured warnings detected.")

    print("\n" + "=" * 45)
    print("SCOUT v0.9.1 REPORTING COMPLETE")
    print("=" * 45)

except requests.exceptions.RequestException as error:
    print("CONNECTION ERROR:", error)

except (ValueError, TypeError, KeyError) as error:
    print("PROCESSING ERROR:", error)



# ==========================================
# ATLAS SCOUT v1.0
# ADVANCED RISK DETECTION
# ==========================================

import requests

print("=" * 50)
print("       ATLAS SCOUT v1.0")
print("       ADVANCED RISK ENGINE")
print("=" * 50)

# Experimental screening settings
MIN_LIQUIDITY = 10000
CRITICAL_LIQUIDITY = 2000
HIGH_VOLUME_RATIO = 5

def analyze_token(pair):

    base = pair.get("baseToken") or {}
    liquidity = pair.get("liquidity") or {}
    volume = pair.get("volume") or {}

    liq = liquidity.get("usd")
    vol = volume.get("h24")
    price = pair.get("priceUsd")
    market_cap = pair.get("marketCap")

    warnings = []
    score = 0

    # 1. Missing data checks
    required = {
        "Liquidity": liq,
        "Volume": vol,
        "Price": price,
        "Market cap": market_cap
    }

    missing = [
        name for name, value in required.items()
        if value is None
    ]

    if missing:
        warnings.append(
            "Missing data: " + ", ".join(missing)
        )
        score += min(40, len(missing) * 10)

    # 2. Liquidity screening
    if liq is not None:

        if liq < CRITICAL_LIQUIDITY:
            warnings.append("Critically low liquidity")
            score += 40

        elif liq < MIN_LIQUIDITY:
            warnings.append("Low liquidity")
            score += 20

    # 3. Volume analysis
    if liq is not None and vol is not None and liq > 0:

        ratio = vol / liq

        if ratio > HIGH_VOLUME_RATIO:
            warnings.append(
                "Unusually high volume/liquidity ratio"
            )
            score += 15

    # 4. Market cap consistency check
    if market_cap is not None:

        if market_cap <= 0:
            warnings.append("Invalid market cap")
            score += 30

    # 5. Data confidence
    if len(missing) >= 2:
        confidence = "LOW"

    elif len(missing) == 1:
        confidence = "LIMITED"

    else:
        confidence = "BETTER DATA COVERAGE"

    # Cap experimental score
    score = min(score, 100)

    # Classification
    if score >= 60:
        status = "RED"

    elif score >= 20:
        status = "YELLOW"

    else:
        status = "GREEN"

    return {
        "name": base.get("name") or "Unknown",
        "symbol": base.get("symbol") or "N/A",
        "risk_score": score,
        "status": status,
        "confidence": confidence,
        "warnings": warnings
    }


# Retrieve latest Solana token profiles
profile_url = (
    "https://api.dexscreener.com/token-profiles/latest/v1"
)

try:
    response = requests.get(profile_url, timeout=15)
    response.raise_for_status()

    profiles = response.json()

    selected = list({
        p["tokenAddress"]: p
        for p in profiles
        if p.get("chainId") == "solana"
        and p.get("tokenAddress")
    }.values())[:5]

    print("\nTOKENS SELECTED:", len(selected))

    for token in selected:

        address = token["tokenAddress"]

        url = (
            "https://api.dexscreener.com/token-pairs/v1/"
            f"solana/{address}"
        )

        result = requests.get(url, timeout=15)
        result.raise_for_status()

        pools = result.json()

        if not pools:
            print("\nNO POOL DATA:", address)
            continue

        pair = max(
            pools,
            key=lambda p: (
                (p.get("liquidity") or {}).get("usd") or 0
            )
        )

        report = analyze_token(pair)

        print("\n" + "-" * 45)
        print("TOKEN:", report["name"])
        print("SYMBOL:", report["symbol"])
        print("RISK SCORE:", report["risk_score"], "/ 100")
        print("STATUS:", report["status"])
        print("DATA CONFIDENCE:", report["confidence"])

        if report["warnings"]:
            for warning in report["warnings"]:
                print("WARNING:", warning)
        else:
            print("No configured warnings.")

    print("\nSCOUT v1.0 ANALYSIS COMPLETE")

except requests.exceptions.RequestException as error:
    print("CONNECTION ERROR:", error)

except (ValueError, TypeError, KeyError) as error:
    print("PROCESSING ERROR:", error)



def explain_risk(pair):
    base = pair.get("baseToken") or {}
    liquidity_data = pair.get("liquidity") or {}
    volume_data = pair.get("volume") or {}

    liquidity = liquidity_data.get("usd")
    volume = volume_data.get("h24")
    price = pair.get("priceUsd")
    market_cap = pair.get("marketCap")

    score = 0
    signals = []
    missing = []

    fields = {
        "Liquidity": liquidity,
        "24h Volume": volume,
        "Price": price,
        "Market Cap": market_cap
    }

    for field, value in fields.items():
        if value is None:
            missing.append(field)

    if missing:
        score += min(40, len(missing) * 10)
        signals.append(
            "Missing information: " + ", ".join(missing)
        )

    if liquidity is not None:
        if liquidity < 2000:
            score += 40
            signals.append("Critical liquidity warning")
        elif liquidity < 10000:
            score += 20
            signals.append("Low liquidity warning")

    if liquidity is not None and volume is not None and liquidity > 0:
        ratio = volume / liquidity

        if ratio > 5:
            score += 15
            signals.append("Unusually high volume/liquidity ratio")

    if market_cap is not None and market_cap <= 0:
        score += 30
        signals.append("Invalid market cap")

    score = min(score, 100)

    if score >= 60:
        status = "RED"
    elif score >= 20:
        status = "YELLOW"
    else:
        status = "GREEN"

    if len(missing) >= 2:
        confidence = "LOW"
    elif len(missing) == 1:
        confidence = "LIMITED"
    else:
        confidence = "BETTER DATA COVERAGE"

    return {
        "name": base.get("name") or "Unknown",
        "symbol": base.get("symbol") or "N/A",
        "score": score,
        "status": status,
        "confidence": confidence,
        "signals": signals,
        "missing": missing
    }


print("ATLAS v1.1 EXPLANATION ENGINE")
print("Engine loaded successfully.")
print("Ready to explain risk reports.")



import requests

print("=" * 50)
print("       ATLAS SCOUT v1.1")
print("       EXPLAINABLE RISK SCANNER")
print("=" * 50)

profile_url = "https://api.dexscreener.com/token-profiles/latest/v1"

try:
    response = requests.get(profile_url, timeout=15)
    response.raise_for_status()

    profiles = response.json()

    selected = list({
        p["tokenAddress"]: p
        for p in profiles
        if p.get("chainId") == "solana"
        and p.get("tokenAddress")
    }.values())[:5]

    print("\nTOKENS ANALYZED:", len(selected))

    for token in selected:
        address = token["tokenAddress"]

        url = f"https://api.dexscreener.com/token-pairs/v1/solana/{address}"

        result = requests.get(url, timeout=15)
        result.raise_for_status()

        pools = result.json()

        if not pools:
            print("\nNO POOL DATA:", address)
            continue

        pair = max(
            pools,
            key=lambda p: (
                (p.get("liquidity") or {}).get("usd") or 0
            )
        )

        report = explain_risk(pair)

        print("\n" + "-" * 45)
        print("TOKEN:", report["name"])
        print("SYMBOL:", report["symbol"])
        print("RISK SCORE:", report["score"], "/ 100")
        print("STATUS:", report["status"])
        print("DATA CONFIDENCE:", report["confidence"])

        print("\nRISK EXPLANATION:")

        if report["signals"]:
            for signal in report["signals"]:
                print("-", signal)
        else:
            print("- No configured warning signals detected.")

        if report["missing"]:
            print("\nUNKNOWN INFORMATION:")
            for field in report["missing"]:
                print("-", field)
        else:
            print("\nUNKNOWN INFORMATION:")
            print("- No missing fields among those checked.")

    print("\nATLAS v1.1 SCAN COMPLETE")

except requests.exceptions.RequestException as error:
    print("\nCONNECTION ERROR:", error)

except (ValueError, TypeError, KeyError) as error:
    print("\nPROCESSING ERROR:", error)



test_cases = [
    {
        "name": "Missing Liquidity",
        "pair": {
            "baseToken": {"name": "Test A", "symbol": "A"},
            "liquidity": {},
            "volume": {"h24": 5000},
            "priceUsd": "0.01",
            "marketCap": 100000
        }
    },
    {
        "name": "Critical Liquidity",
        "pair": {
            "baseToken": {"name": "Test B", "symbol": "B"},
            "liquidity": {"usd": 1000},
            "volume": {"h24": 500},
            "priceUsd": "0.01",
            "marketCap": 100000
        }
    },
    {
        "name": "High Volume Ratio",
        "pair": {
            "baseToken": {"name": "Test C", "symbol": "C"},
            "liquidity": {"usd": 10000},
            "volume": {"h24": 60000},
            "priceUsd": "0.01",
            "marketCap": 100000
        }
    },
    {
        "name": "Complete Data",
        "pair": {
            "baseToken": {"name": "Test D", "symbol": "D"},
            "liquidity": {"usd": 50000},
            "volume": {"h24": 10000},
            "priceUsd": "0.01",
            "marketCap": 100000
        }
    }
]

print("=" * 45)
print("ATLAS v1.2 - RELIABILITY TEST LAB")
print("=" * 45)

for test in test_cases:
    report = explain_risk(test["pair"])

    print("\nTEST:", test["name"])
    print("SCORE:", report["score"])
    print("STATUS:", report["status"])
    print("SIGNALS:", report["signals"])

print("\nTEST LAB COMPLETE")



def explain_risk(pair):
    base = pair.get("baseToken") or {}
    liquidity_data = pair.get("liquidity") or {}
    volume_data = pair.get("volume") or {}

    liquidity = liquidity_data.get("usd")
    volume = volume_data.get("h24")
    price = pair.get("priceUsd")
    market_cap = pair.get("marketCap")

    score = 0
    signals = []
    missing = []
    critical_warning = False

    fields = {
        "Liquidity": liquidity,
        "24h Volume": volume,
        "Price": price,
        "Market Cap": market_cap
    }

    for field, value in fields.items():
        if value is None:
            missing.append(field)

    if missing:
        score += min(40, len(missing) * 10)
        signals.append(
            "Missing information: " + ", ".join(missing)
        )

    if liquidity is not None:
        if liquidity < 2000:
            score += 40
            critical_warning = True
            signals.append("Critical liquidity warning")
        elif liquidity < 10000:
            score += 20
            signals.append("Low liquidity warning")

    if liquidity is not None and volume is not None and liquidity > 0:
        ratio = volume / liquidity

        if ratio > 5:
            score += 15
            signals.append("Unusually high volume/liquidity ratio")

    if market_cap is not None and market_cap <= 0:
        score += 30
        signals.append("Invalid market cap")

    score = min(score, 100)

    if critical_warning or score >= 60:
        status = "RED"
    elif score >= 20:
        status = "YELLOW"
    else:
        status = "GREEN"

    if len(missing) >= 2:
        confidence = "LOW"
    elif len(missing) == 1:
        confidence = "LIMITED"
    else:
        confidence = "BETTER DATA COVERAGE"

    return {
        "name": base.get("name") or "Unknown",
        "symbol": base.get("symbol") or "N/A",
        "score": score,
        "status": status,
        "confidence": confidence,
        "signals": signals,
        "missing": missing
    }


print("ATLAS v1.3 SEVERITY ENGINE")
print("Updated successfully.")



print("=" * 45)
print("ATLAS v1.3 - SEVERITY TEST")
print("=" * 45)

for test in test_cases:
    report = explain_risk(test["pair"])

    print("\nTEST:", test["name"])
    print("SCORE:", report["score"], "/ 100")
    print("STATUS:", report["status"])
    print("SIGNALS:", report["signals"])

print("\nEXPECTED RESULTS:")
print("Missing Liquidity: GREEN")
print("Critical Liquidity: RED")
print("High Volume Ratio: GREEN")
print("Complete Data: GREEN")

print("\nSEVERITY TEST COMPLETE")



from datetime import datetime, timezone
import pandas as pd

# Historical scan storage
atlas_history = []

def save_scan(report):
    record = {
        "timestamp": datetime.now(timezone.utc).strftime(
            "%Y-%m-%d %H:%M:%S UTC"
        ),
        "name": report["name"],
        "symbol": report["symbol"],
        "risk_score": report["score"],
        "status": report["status"],
        "confidence": report["confidence"],
        "signals": " | ".join(report["signals"])
    }

    atlas_history.append(record)

def show_history():
    if not atlas_history:
        print("No historical scans recorded yet.")
        return

    history_df = pd.DataFrame(atlas_history)
    display(history_df)

print("=" * 45)
print("ATLAS v1.4 - HISTORICAL MEMORY")
print("=" * 45)
print("History system initialized.")
print("Records stored:", len(atlas_history))



import requests

print("=" * 50)
print("       ATLAS SCOUT v1.4")
print("       HISTORICAL SCAN SYSTEM")
print("=" * 50)

profile_url = "https://api.dexscreener.com/token-profiles/latest/v1"

try:
    response = requests.get(profile_url, timeout=15)
    response.raise_for_status()
    profiles = response.json()

    selected = list({
        p["tokenAddress"]: p
        for p in profiles
        if p.get("chainId") == "solana"
        and p.get("tokenAddress")
    }.values())[:5]

    print("\nTOKENS ANALYZED:", len(selected))

    for token in selected:
        address = token["tokenAddress"]

        url = f"https://api.dexscreener.com/token-pairs/v1/solana/{address}"
        result = requests.get(url, timeout=15)
        result.raise_for_status()

        pools = result.json()

        if not pools:
            print("\nNO POOL DATA:", address)
            continue

        pair = max(
            pools,
            key=lambda p: (
                (p.get("liquidity") or {}).get("usd") or 0
            )
        )

        report = explain_risk(pair)

        # Save this scan to historical memory
        save_scan(report)

        print("\n" + "-" * 45)
        print("TOKEN:", report["name"])
        print("RISK SCORE:", report["score"], "/ 100")
        print("STATUS:", report["status"])
        print("DATA CONFIDENCE:", report["confidence"])
        print("HISTORY: SAVED")

    print("\nTOTAL HISTORICAL RECORDS:", len(atlas_history))
    print("\nATLAS v1.4 SCAN COMPLETE")

except requests.exceptions.RequestException as error:
    print("\nCONNECTION ERROR:", error)

except (ValueError, TypeError, KeyError) as error:
    print("\nPROCESSING ERROR:", error)



print("=" * 50)
print("       ATLAS SCOUT")
print("       HISTORICAL DASHBOARD")
print("=" * 50)

show_history()

print("\nHISTORY SUMMARY")
print("-" * 35)

history_df = pd.DataFrame(atlas_history)

if not history_df.empty:
    print("Total records:", len(history_df))
    print("Unique tokens:", history_df["symbol"].nunique())
    print("Average risk score:", round(
        history_df["risk_score"].mean(), 2
    ))

    print("\nSTATUS COUNTS:")
    print(history_df["status"].value_counts())

else:
    print("No records available.")



def compare_scans():
    if len(atlas_history) < 2:
        print("Not enough records to compare.")
        return

    history_df = pd.DataFrame(atlas_history)

    print("=" * 50)
    print("       ATLAS v1.5")
    print("       SCAN COMPARISON")
    print("=" * 50)

    for symbol in history_df["symbol"].unique():
        token_history = history_df[
            history_df["symbol"] == symbol
        ].copy()

        if len(token_history) < 2:
            continue

        token_history["timestamp"] = pd.to_datetime(
            token_history["timestamp"],
            utc=True
        )

        token_history = token_history.sort_values("timestamp")

        previous = token_history.iloc[-2]
        latest = token_history.iloc[-1]

        change = (
            latest["risk_score"] - previous["risk_score"]
        )

        print("\nTOKEN:", symbol)
        print("PREVIOUS SCORE:", previous["risk_score"])
        print("LATEST SCORE:", latest["risk_score"])
        print("SCORE CHANGE:", change)

    print("\nCOMPARISON COMPLETE")


print("ATLAS v1.5 COMPARISON ENGINE")
print("Engine loaded successfully.")



# Create two fictional historical records
# These are test records, not real token data.

test_report_1 = {
    "name": "Test Token",
    "symbol": "TEST",
    "score": 10,
    "status": "GREEN",
    "confidence": "BETTER DATA COVERAGE",
    "signals": []
}

test_report_2 = {
    "name": "Test Token",
    "symbol": "TEST",
    "score": 30,
    "status": "YELLOW",
    "confidence": "LIMITED",
    "signals": ["Low liquidity warning"]
}

save_scan(test_report_1)
save_scan(test_report_2)

print("Two test scans saved.")
print("Running comparison...\n")

compare_scans()



# Separate real scan records from fictional tests

test_symbols = {"TEST"}

dashboard_history = [
    record for record in atlas_history
    if record["symbol"] not in test_symbols
]

dashboard_df = pd.DataFrame(dashboard_history)

print("=" * 50)
print("       ATLAS v1.6")
print("       VISUAL ANALYTICS")
print("=" * 50)

print("\nREAL SCAN RECORDS:", len(dashboard_df))

if not dashboard_df.empty:
    print("UNIQUE TOKENS:", dashboard_df["symbol"].nunique())
    print("AVERAGE RISK SCORE:",
          round(dashboard_df["risk_score"].mean(), 2))
else:
    print("No real scan records available.")

print("\nDashboard data prepared.")



import matplotlib.pyplot as plt

if not dashboard_df.empty:

    plt.figure(figsize=(11, 5))

    plt.bar(
        dashboard_df["symbol"],
        dashboard_df["risk_score"]
    )

    plt.title("ATLAS - Token Risk Scores")
    plt.xlabel("Token")
    plt.ylabel("Experimental Risk Score")
    plt.ylim(0, 100)

    plt.grid(axis="y", alpha=0.25)
    plt.tight_layout()
    plt.show()

else:
    print("No scan data available for chart.")



if not dashboard_df.empty:

    status_counts = dashboard_df["status"].value_counts()

    plt.figure(figsize=(7, 7))

    plt.pie(
        status_counts,
        labels=status_counts.index,
        autopct="%1.1f%%",
        startangle=90
    )

    plt.title("ATLAS - Risk Status Distribution")
    plt.tight_layout()
    plt.show()

else:
    print("No scan data available.")



if not dashboard_df.empty:

    overview = dashboard_df[
        ["name", "symbol", "risk_score", "status", "confidence"]
    ].copy()

    overview = overview.sort_values(
        "risk_score",
        ascending=False
    )

    display(
        overview.style
        .format({"risk_score": "{:.0f}/100"})
        .set_caption("ATLAS - Token Research Overview")
    )

else:
    print("No research data available.")



def monitor_latest_scan():
    print("=" * 50)
    print("       ATLAS v1.7")
    print("       MONITORING REPORT")
    print("=" * 50)

    history_df = pd.DataFrame(atlas_history)

    if history_df.empty:
        print("No historical records available.")
        return

    for symbol in history_df["symbol"].unique():

        token_history = history_df[
            history_df["symbol"] == symbol
        ].copy()

        if len(token_history) < 2:
            continue

        previous = token_history.iloc[-2]
        latest = token_history.iloc[-1]

        score_change = (
            latest["risk_score"] - previous["risk_score"]
        )

        print("\nTOKEN:", symbol)
        print("PREVIOUS SCORE:", previous["risk_score"])
        print("LATEST SCORE:", latest["risk_score"])

        if score_change > 0:
            print("CHANGE: Score increased by", score_change)
        elif score_change < 0:
            print("CHANGE: Score decreased by", abs(score_change))
        else:
            print("CHANGE: No score change")

        print("PREVIOUS STATUS:", previous["status"])
        print("LATEST STATUS:", latest["status"])

    print("\nMONITORING REPORT COMPLETE")


print("ATLAS v1.7 MONITORING ENGINE")
print("Loaded successfully.")



print("RUNNING ATLAS MONITORING...\n")

monitor_latest_scan()



def monitor_latest_scan():

    print("=" * 50)
    print("       ATLAS v1.7")
    print("       MONITORING REPORT")
    print("=" * 50)

    history_df = pd.DataFrame(atlas_history)

    if history_df.empty:
        print("No historical records available.")
        return

    # Exclude fictional test records
    history_df = history_df[
        history_df["symbol"] != "TEST"
    ]

    comparisons = 0

    for symbol in history_df["symbol"].unique():

        token_history = history_df[
            history_df["symbol"] == symbol
        ].copy()

        if len(token_history) < 2:
            continue

        token_history["timestamp"] = pd.to_datetime(
            token_history["timestamp"],
            utc=True
        )

        token_history = token_history.sort_values("timestamp")

        previous = token_history.iloc[-2]
        latest = token_history.iloc[-1]

        score_change = (
            latest["risk_score"] - previous["risk_score"]
        )

        comparisons += 1

        print("\nTOKEN:", symbol)
        print("PREVIOUS SCORE:", previous["risk_score"])
        print("LATEST SCORE:", latest["risk_score"])
        print("SCORE CHANGE:", score_change)
        print("STATUS:", previous["status"], "->", latest["status"])
        print("CONFIDENCE:", previous["confidence"], "->", latest["confidence"])

    if comparisons == 0:
        print("\nNo repeated real-token scans available yet.")
        print("Run another scan to build historical comparisons.")

    print("\nMONITORING REPORT COMPLETE")


print("ATLAS MONITORING ENGINE UPDATED.")



print("RUNNING CLEAN ATLAS MONITOR...\n")
monitor_latest_scan()



import requests

print("=" * 50)
print("       ATLAS v1.8")
print("       WATCHLIST INITIALIZATION")
print("=" * 50)

url = "https://api.dexscreener.com/token-profiles/latest/v1"

response = requests.get(url, timeout=20)
profiles = response.json()

atlas_watchlist = []
seen_addresses = set()

for profile in profiles:

    if profile.get("chainId") != "solana":
        continue

    address = profile.get("tokenAddress")

    if not address or address in seen_addresses:
        continue

    seen_addresses.add(address)

    atlas_watchlist.append({
        "name": profile.get("description") or "Unknown",
        "symbol": profile.get("symbol") or "Unknown",
        "address": address
    })

    if len(atlas_watchlist) == 5:
        break

print("\nWATCHLIST CREATED")
print("TOKENS:", len(atlas_watchlist))

for token in atlas_watchlist:
    print("\nNAME:", token["name"])
    print("SYMBOL:", token["symbol"])

print("\nWATCHLIST INITIALIZATION COMPLETE")



import requests

print("=" * 50)
print("       ATLAS v1.8")
print("       WATCHLIST ENRICHMENT")
print("=" * 50)

for token in atlas_watchlist:

    url = (
        "https://api.dexscreener.com/token-pairs/v1/solana/"
        + token["address"]
    )

    try:
        response = requests.get(url, timeout=20)
        pairs = response.json()

        if pairs:
            pair = max(
                pairs,
                key=lambda p: (p.get("liquidity") or {}).get("usd") or 0
            )

            base = pair.get("baseToken") or {}

            token["name"] = base.get("name") or "Unknown"
            token["symbol"] = base.get("symbol") or "Unknown"

        else:
            token["name"] = "Unknown"
            token["symbol"] = "Unknown"

    except Exception:
        token["name"] = "Unknown"
        token["symbol"] = "Unknown"

for token in atlas_watchlist:
    print("\nNAME:", token["name"])
    print("SYMBOL:", token["symbol"])

print("\nWATCHLIST ENRICHMENT COMPLETE")



print("=" * 50)
print("       ATLAS v1.8")
print("       WATCHLIST VALIDATION")
print("=" * 50)

addresses = [
    token["address"]
    for token in atlas_watchlist
]

print("TOTAL ENTRIES:", len(atlas_watchlist))
print("UNIQUE ADDRESSES:", len(set(addresses)))
print("MISSING ADDRESSES:", sum(
    not address for address in addresses
))

if (
    len(atlas_watchlist) == 5
    and len(set(addresses)) == 5
    and all(addresses)
):
    print("\nWATCHLIST VALIDATION: PASSED")
else:
    print("\nWATCHLIST VALIDATION: NEEDS REVIEW")

print("\nVALIDATION COMPLETE")



from datetime import datetime, timezone
import requests
import pandas as pd

atlas_watchlist_history = []

print("=" * 50)
print("       ATLAS v1.8")
print("       WATCHLIST SCAN")
print("=" * 50)

for token in atlas_watchlist:

    url = (
        "https://api.dexscreener.com/token-pairs/v1/solana/"
        + token["address"]
    )

    try:
        response = requests.get(url, timeout=20)
        response.raise_for_status()
        pairs = response.json()

        if not pairs:
            print("\n", token["symbol"], "- No pair data returned")
            continue

        pair = max(
            pairs,
            key=lambda p: (p.get("liquidity") or {}).get("usd") or 0
        )

        liquidity = (pair.get("liquidity") or {}).get("usd")
        volume = (pair.get("volume") or {}).get("h24")
        market_cap = pair.get("marketCap")

        record = {
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "name": token["name"],
            "symbol": token["symbol"],
            "address": token["address"],
            "liquidity": liquidity,
            "volume_24h": volume,
            "market_cap": market_cap
        }

        atlas_watchlist_history.append(record)

        print("\nTOKEN:", token["symbol"])
        print("LIQUIDITY:", liquidity)
        print("24H VOLUME:", volume)
        print("MARKET CAP:", market_cap)

    except Exception as error:
        print("\n", token["symbol"], "- Scan failed:", str(error))

print("\n" + "=" * 50)
print("WATCHLIST SCAN COMPLETE")
print("SUCCESSFUL OBSERVATIONS:", len(atlas_watchlist_history))
print("=" * 50)



watchlist_df = pd.DataFrame(atlas_watchlist_history)

print("=" * 50)
print("       ATLAS v1.8")
print("       WATCHLIST SNAPSHOT")
print("=" * 50)

if not watchlist_df.empty:

    display(
        watchlist_df[
            [
                "name",
                "symbol",
                "liquidity",
                "volume_24h",
                "market_cap"
            ]
        ].style.set_caption("ATLAS - Fixed Watchlist Snapshot")
    )

    print("\nDATA QUALITY")
    print("Total observations:", len(watchlist_df))
    print(
        "Missing liquidity values:",
        watchlist_df["liquidity"].isna().sum()
    )
    print(
        "Missing volume values:",
        watchlist_df["volume_24h"].isna().sum()
    )
    print(
        "Missing market cap values:",
        watchlist_df["market_cap"].isna().sum()
    )

else:
    print("No observations available.")

print("\nSNAPSHOT COMPLETE")



print("ATLAS v1.9")
print("CHANGE DETECTION ENGINE")
print("-" * 35)

print("Watchlist entries:", len(atlas_watchlist))
print("Historical observations:", len(atlas_watchlist_history))

compare_watchlist_history(atlas_watchlist_history)



def compare_watchlist_history(history):

    print("=" * 50)
    print("       ATLAS v1.9")
    print("       CHANGE DETECTION")
    print("=" * 50)

    if len(history) < 2:
        print("Not enough observations to compare.")
        return

    history_df = pd.DataFrame(history)
    comparisons = 0

    for address in history_df["address"].unique():

        token_history = history_df[
            history_df["address"] == address
        ].copy()

        if len(token_history) < 2:
            continue

        token_history["timestamp"] = pd.to_datetime(
            token_history["timestamp"], utc=True
        )

        token_history = token_history.sort_values("timestamp")

        previous = token_history.iloc[-2]
        latest = token_history.iloc[-1]

        comparisons += 1

        print("\nTOKEN:", latest["symbol"])

        for field in ["liquidity", "volume_24h", "market_cap"]:

            old_value = previous[field]
            new_value = latest[field]

            if pd.isna(old_value) or pd.isna(new_value):
                print(field.upper() + ": UNKNOWN CHANGE")
            else:
                print(
                    field.upper() + " CHANGE:",
                    round(new_value - old_value, 2)
                )

    if comparisons == 0:
        print("\nNo repeated observations yet.")
        print("Run another watchlist scan to compare changes.")

    print("\nCHANGE DETECTION COMPLETE")


print("ATLAS v1.9 ENGINE RESTORED.")



print("RUNNING ATLAS v1.9...\n")

compare_watchlist_history(atlas_watchlist_history)



import requests
from datetime import datetime, timezone

print("=" * 50)
print("       ATLAS v1.9")
print("       SECOND WATCHLIST SCAN")
print("=" * 50)

for token in atlas_watchlist:

    url = (
        "https://api.dexscreener.com/token-pairs/v1/solana/"
        + token["address"]
    )

    try:
        response = requests.get(url, timeout=20)
        response.raise_for_status()
        pairs = response.json()

        if not pairs:
            print("\n", token["symbol"], "- No data returned")
            continue

        pair = max(
            pairs,
            key=lambda p: (p.get("liquidity") or {}).get("usd") or 0
        )

        record = {
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "name": token["name"],
            "symbol": token["symbol"],
            "address": token["address"],
            "liquidity": (pair.get("liquidity") or {}).get("usd"),
            "volume_24h": (pair.get("volume") or {}).get("h24"),
            "market_cap": pair.get("marketCap")
        }

        atlas_watchlist_history.append(record)

        print("\nTOKEN:", token["symbol"])
        print("Observation saved.")

    except Exception as error:
        print("\n", token["symbol"], "- Scan failed:", str(error))

print("\nSECOND SCAN COMPLETE")
print("TOTAL OBSERVATIONS:", len(atlas_watchlist_history))



print("RUNNING ATLAS CHANGE DETECTION...\n")

compare_watchlist_history(atlas_watchlist_history)



!pip -q install streamlit
print("ATLAS WEB FRAMEWORK INSTALLED.")



%%writefile app.py
import streamlit as st

st.set_page_config(
    page_title="ATLAS | Research Terminal",
    page_icon="🌌",
    layout="wide"
)

st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #080D1B, #111A30, #090D1A);
    color: #E8EAF6;
}
h1, h2, h3 {
    color: #E6DFFF;
}
</style>
""", unsafe_allow_html=True)

st.title("🌌 ATLAS")
st.caption("INTELLIGENCE & RESEARCH TERMINAL · VERSION 2.0")

st.divider()

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("WATCHLIST", "05")

with col2:
    st.metric("OBSERVATIONS", "10")

with col3:
    st.metric("ENGINE", "ONLINE")

st.subheader("WATCHLIST OVERVIEW")

st.info("Your ATLAS dashboard is initializing.")

st.divider()

st.caption("ATLAS · OBSERVE. ANALYZE. UNDERSTAND.")



!streamlit run app.py &>/content/streamlit.log &
!npx localtunnel --port 8501



%%writefile app.py
import streamlit as st

st.set_page_config(
    page_title="ATLAS | Research Terminal",
    page_icon="🌌",
    layout="wide"
)

st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #080D1B, #111A30, #090D1A);
    color: #E8EAF6;
}
h1, h2, h3, p, label {
    color: #E6DFFF !important;
}
.atlas-card {
    background: #17223A;
    border: 1px solid #34415F;
    border-radius: 12px;
    padding: 22px;
    text-align: center;
}
.atlas-number {
    font-size: 34px;
    font-weight: bold;
    color: #E6DFFF;
}
.atlas-label {
    color: #9BAAC5;
    font-size: 12px;
    letter-spacing: 2px;
}
</style>
""", unsafe_allow_html=True)

st.title("🌌 ATLAS")
st.caption("INTELLIGENCE & RESEARCH TERMINAL · VERSION 2.0")

st.divider()

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("""
    <div class="atlas-card">
    <div class="atlas-label">WATCHLIST</div>
    <div class="atlas-number">05</div>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="atlas-card">
    <div class="atlas-label">OBSERVATIONS</div>
    <div class="atlas-number">10</div>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div class="atlas-card">
    <div class="atlas-label">ENGINE</div>
    <div class="atlas-number">ONLINE</div>
    </div>
    """, unsafe_allow_html=True)

st.subheader("WATCHLIST OVERVIEW")

st.info("Your ATLAS research dashboard is initializing.")

st.divider()

st.caption("ATLAS · OBSERVE. ANALYZE. UNDERSTAND.")


!pkill -f streamlit

!streamlit run app.py &>/content/streamlit.log &

!npx localtunnel --port 8501

print("ATLAS SERVER LOG:")
!cat /content/streamlit.log

print("\nSERVER PROCESS:")
!pgrep -af streamlit

!streamlit run app.py --server.port 8501 --server.headless true > /content/streamlit.log 2>&1 &

!pgrep -af streamlit

!npx localtunnel --port 8501


with open("app.py", "r") as file:
    print(file.read())


import requests

response = requests.get("http://127.0.0.1:8501")

print("STATUS CODE:", response.status_code)
print("PAGE TITLE FOUND:", "ATLAS" in response.text)
print("RESPONSE PREVIEW:")
print(response.text[:500])

!streamlit run app.py --server.port 8501 --server.headless true > /content/streamlit.log 2>&1 &

!pgrep -af streamlit

import requests

response = requests.get("http://127.0.0.1:8501", timeout=10)

print("STATUS CODE:", response.status_code)
print("ATLAS PAGE FOUND:", "ATLAS" in response.text)

!npx localtunnel --port 8501

print("SERVER LOG:")
!tail -40 /content/streamlit.log

import subprocess
import time
import requests

server = subprocess.Popen(
    [
        "streamlit", "run", "app.py",
        "--server.port", "8501",
        "--server.headless", "true"
    ],
    stdout=open("/content/atlas_server.log", "w"),
    stderr=subprocess.STDOUT
)

time.sleep(5)

print("SERVER PROCESS:", server.poll())
try:
    response = requests.get("http://127.0.0.1:8501", timeout=10)
    print("HTTP STATUS:", response.status_code)
except Exception as error:
    print("CONNECTION ERROR:", error)

!npx localtunnel --port 8501

import requests

r = requests.get("http://127.0.0.1:8501")

print("CONTENT TYPE:", r.headers.get("content-type"))
print("FIRST 1000 CHARACTERS:")
print(r.text[:1000])

!streamlit run app.py --server.port 8501 --server.headless true

!npx localtunnel --port 8501

import subprocess
import time

server = subprocess.Popen(
    ["streamlit", "run", "app.py",
     "--server.port", "8501",
     "--server.headless", "true"],
    stdout=subprocess.DEVNULL,
    stderr=subprocess.DEVNULL
)

time.sleep(5)

tunnel = subprocess.Popen(
    ["npx", "localtunnel", "--port", "8501"]
)

print("ATLAS SERVER AND TUNNEL STARTED.")

!pgrep -af "streamlit|localtunnel"

!ps -ef | grep localtunnel

!curl -I --max-time 10 http://127.0.0.1:8501

!ps -ef | grep -E "localtunnel|lt --port"

!curl -s https://loca.lt
