from pathlib import Path

RECEIPT = '"Video promosi produk 30 detik bersuara Bahasa Indonesia, siap posting, tanpa syuting dan tanpa rekam suara sendiri: kirim foto produknya, kami yang kerjakan." The Scout of The Way In (runbynobody.com/wayin): 24 out of 100, then 58 after my answer. Way in number 1637.'


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(RECEIPT, encoding="utf-8")


if __name__ == "__main__":
    main()
