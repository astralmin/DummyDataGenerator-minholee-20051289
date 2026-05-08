import json
import sys

from generators import generate_samples


def main(count: int = 10, output_path: str | None = None) -> None:
    samples = generate_samples(count)
    data = json.dumps([s.to_dict() for s in samples], ensure_ascii=False, indent=2)

    if output_path:
        with open(output_path, "w", encoding="utf-8") as f:
            f.write(data)
        print(f"저장 완료: {output_path}")
    else:
        sys.stdout.buffer.write(data.encode("utf-8"))
        sys.stdout.buffer.write(b"\n")


if __name__ == "__main__":
    args = sys.argv[1:]
    n = int(args[0]) if args else 10
    out = args[1] if len(args) > 1 else None
    main(n, out)
