import json
import time
from pathlib import Path
import urllib.request
import urllib.error

CARDS_JSON = Path("data/cards.json")
TEXTURES_DIR = Path("data/textures")
URL_TEMPLATE = "https://gwent.one/image/gwent/assets/card/art/low/{art_id}.jpg"
DELAY_SECONDS = 0.3


def download_one(art_id: int, dest: Path) -> bool:
    url = URL_TEMPLATE.format(art_id=art_id)
    try:
        urllib.request.urlretrieve(url, dest)
        return True
    except urllib.error.HTTPError as e:
        print(f"  ✗ {art_id}: HTTP {e.code}")
        return False
    except Exception as e:
        print(f"  ✗ {art_id}: {e}")
        return False


def main():
    TEXTURES_DIR.mkdir(parents=True, exist_ok=True)

    with open(CARDS_JSON, encoding="utf-8") as f:
        cards = json.load(f)

    total = len(cards)
    ok = 0
    skipped = 0
    failed = 0

    for i, (card_id, data) in enumerate(cards.items(), 1):
        art_id = data.get("ingameArtId")
        if art_id is None:
            skipped += 1
            continue

        dest = TEXTURES_DIR / f"{card_id}.jpg"
        if dest.exists():
            skipped += 1
            continue

        print(f"[{i}/{total}] {card_id} (art {art_id}) ... ", end="")
        if download_one(art_id, dest):
            print("OK")
            ok += 1
        else:
            failed += 1
        time.sleep(DELAY_SECONDS)

    print(f"\nDone. OK: {ok}, skipped: {skipped}, failed: {failed}")


if __name__ == "__main__":
    main()