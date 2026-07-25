import requests
import time

API = "bARD7Mm0g7deV3Wf8Xv5Gnvm3hoB8J"
BASE = "https://simsms.org/priemnik.php"


def get_countries():
    res = requests.get(BASE, params={
        "metod": "get_countries",
        "apikey": API
    })

    data = res.json()

    if isinstance(data, dict):
        data = data.get("data", [])

    return [c["code"] for c in data if "code" in c]


def get_count(country, service):
    try:
        res = requests.get(BASE, params={
            "metod": "get_count_new",
            "country": country,
            "service": service,
            "apikey": API
        })
        return int(res.json().get("online", 0))
    except:
        return 0


def get_price(country, service):
    try:
        res = requests.get(BASE, params={
            "metod": "get_service_price",
            "country": country,
            "service": service,
            "apikey": API
        })
        return float(res.json().get("price", 0))
    except:
        return None


def find_best(service):
    countries = get_countries()
    print("🌍 国家数量:", len(countries))

    valid = []

    for c in countries:
        count = get_count(c, service)
        time.sleep(0.3)

        if count <= 0:
            continue

        price = get_price(c, service)
        time.sleep(0.3)

        print(f"{c} -> 💰{price} | 📦{count}")

        if price:
            valid.append((c, price, count))

    if not valid:
        print("❌ 没有可用国家")
        return None

    valid.sort(key=lambda x: x[1])

    print("\n🔥 TOP 10:")
    for v in valid[:10]:
        print(v)

    return valid[0]


def main():
    service = "opt19"
    best = find_best(service)
    print("\n🚀 最优:", best)


if __name__ == "__main__":
    main()