"""Проверка локального сервера со стандартным каталогом www."""
import sys
from http.client import HTTPConnection
from pathlib import Path


def main(port: int) -> None:
    root = Path(__file__).resolve().parents[1] / "www"
    for method, path, status in (
        ("GET", "/", 200),
        ("HEAD", "/", 200),
        ("GET", "/guide/", 200),
        ("GET", "/missing.txt", 404),
    ):
        conn = HTTPConnection("127.0.0.1", port, timeout=5)
        try:
            conn.request(method, path)
            with conn.getresponse() as response:
                data = response.read()
                print(f"{method} {path} -> {response.status}")
                assert response.status == status
                if status == 200:
                    expected = (root / path.strip("/") / "index.html").read_bytes()
                    assert int(response.getheader("Content-Length")) == len(expected)
                    assert data == (expected if method == "GET" else b"")
        finally:
            conn.close()


if __name__ == "__main__":
    main(int(sys.argv[1]) if len(sys.argv) > 1 else 8080)
