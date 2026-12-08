# ==========================================
# ATLAS v2.2 — TOKEN DISCOVERY ENGINE
# ==========================================

def discover_latest_tokens():
    url = "https://api.dexscreener.com/token-profiles/latest/v1"

    try:
        response = requests.get(url, timeout=15)
        response.raise_for_status()
        profiles = response.json()

        discovered = []
        seen_addresses = set()

        for token in profiles:
            if token.get("chainId") != "solana":
                continue

            address = token.get("tokenAddress")

            if not address or address in seen_addresses:
                continue

            seen_addresses.add(address)

            discovered.append({
                "address": address,
                "description": token.get("description", "No description"),
                "url": token.get("url", "")
            })

        return discovered

    except Exception as error:
        return {
            "error": str(error)
        }
